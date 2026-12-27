"""Safety checks for pm's local evidence reader. Synthetic records only."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/pm/scripts/review.py'


class Review(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.goal = dict(stage='产品', bar=9, goal='预订会议室', baseline='直接在日历预订',
                         risk='两个同事抢同一时段', criteria={'预订': '实际有且仅有一条记录', '冲突': '保留先到的预约'})
        self.write('goal', self.goal)
        self.assertEqual(self.call('freeze', 'goal', 'lock'), 0)
        self.data = dict(against=self.goal, version='fixture', trials={}, checks={})
        for group, names in [('trials', ['原话', '对照', '反例', '新题', '结果']), ('checks', self.goal['criteria'])]:
            for name in names:
                self.write(name, {'fixture': name})
                self.data[group][name] = dict(finding='synthetic fixture', verified=True, file=name, score=9)
        self.data['trials']['对照'].update(choice='本方案', finding='原日历需手工协调，试用者下次直接在这里预订')

    def write(self, name, data):
        (self.root / name).write_text(json.dumps(data))

    def call(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.root,
                              capture_output=True).returncode

    def verdict(self):
        self.write('review', self.data)
        return self.call('check', 'lock', 'review')

    def test_records_complete(self):
        self.assertEqual(self.verdict(), 0)

    def test_good_execution_cannot_override_user_choice(self):
        for row in self.data['checks'].values():
            row['score'] = 10
        for choice in ('最强竞品', '沿用现状', '暂不解决', '证据不足'):
            with self.subTest(choice=choice):
                self.data['trials']['对照'].update(choice=choice, finding='没有证据表明节约的时间足以抵消迁移成本')
                self.assertEqual(self.verdict(), 1)

    def test_choice_cannot_be_missing_or_assumed(self):
        row = self.data['trials']['对照']
        row.pop('choice')
        self.assertEqual(self.verdict(), 2)
        row.update(choice='功能更多')
        self.assertEqual(self.verdict(), 2)
        row.update(choice='本方案', verified=False, finding='只知道用户说想试，还没观察到实际选择')
        self.assertEqual(self.verdict(), 1)

    def test_lock_cannot_be_overwritten_by_freeze(self):
        self.assertEqual(self.call('freeze', 'goal', 'lock'), 2)

    def test_no_moving_goalposts(self):
        self.goal['criteria'].pop('冲突')
        self.data['checks'].pop('冲突')
        self.assertEqual(self.verdict(), 2)

    def test_average_cannot_hide_a_weak_link(self):
        self.data['checks']['预订']['score'] = 10
        for score in (5.5, 6.5, 8, 8.99):
            self.data['checks']['冲突']['score'] = score
            self.assertEqual(self.verdict(), 1)

    def test_simulated_or_unverified_dependency(self):
        self.data['checks']['预订'].update(score=10, verified=False)
        self.assertEqual(self.verdict(), 1)

    def test_demo_survives_removal_of_capability(self):
        self.data['trials']['反例']['verified'] = False
        self.assertEqual(self.verdict(), 1)

    def test_cannot_reuse_original_trial_as_holdout(self):
        self.data['trials']['新题']['file'] = '对照'
        self.assertEqual(self.verdict(), 2)

    def test_evidence_missing_or_outside_directory(self):
        for path in ('missing', str(SCRIPT), '../outside'):
            self.data['checks']['冲突']['file'] = path
            self.assertEqual(self.verdict(), 2)

    def test_malformed_score(self):
        for value in (True, float('nan'), 11, '9'):
            self.data['checks']['冲突']['score'] = value
            self.assertEqual(self.verdict(), 2)

    def test_passed_plan_can_still_miss_the_original_request(self):
        self.data['trials']['原话'].update(verified=False, finding='已预订，却漏掉无障碍条件')
        self.assertEqual(self.verdict(), 1)

    def test_missing_criterion(self):
        self.data['checks'].pop('预订')
        self.assertEqual(self.verdict(), 2)
