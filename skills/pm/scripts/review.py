"""Local PM review. Checks records, never judges taste or runs supplied files."""
import json
import sys
from pathlib import Path

FIELDS = {"goal", "stage", "baseline", "risk", "bar", "criteria"}
STAGES = {"方案", "原型", "产品"}
TESTS = {"原话", "对照", "反例", "新题", "结果"}
CHOICES = {"本方案", "最强竞品", "沿用现状", "暂不解决", "证据不足"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def words(item):
    return isinstance(item, str) and bool(item.strip())


def read(path):
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    require(isinstance(record, dict), "记录必须是对象")
    return record


def spec(path):
    data = read(path)
    require(set(data) == FIELDS, "目标记录缺字段或含未知字段")
    require(all(words(data[k]) for k in FIELDS - {"bar", "criteria"}), "目标不完整")
    require(data["stage"] in STAGES, "未区分交付阶段")
    require(type(data["bar"]) in (int, float) and 9 <= data["bar"] <= 10, "门槛应为 9–10")
    criteria = data["criteria"]
    require(isinstance(criteria, dict) and criteria, "缺少事先约定的标准")
    require(all(words(k) and words(v) for k, v in criteria.items()), "标准不能为空")
    return data


def check(lock, report):
    goal, result = spec(lock), read(report)
    require(result.get("against") == goal, "目标或标准已变动，重新确认范围并验证")
    require(words(result.get("version")), "缺少受测版本")
    checks = result.get("checks")
    require(isinstance(checks, dict) and set(checks) == set(goal["criteria"]), "逐项对齐原标准")
    root = Path(report).resolve().parent

    def evidence(record):
        require(isinstance(record, dict) and words(record.get("finding")), "缺观察结果")
        require(words(record.get("file")), "缺证据文件")
        path = (root / record["file"]).resolve()
        require(root in path.parents and path.is_file() and path.stat().st_size > 0,
                f"证据不可读或不在记录目录内 {record['file']}")
        with path.open("rb") as stream:
            require(stream.read(1), "空文件")
        return path

    trials = result.get("trials")
    require(isinstance(trials, dict) and set(trials) == TESTS, "缺原话、对照、反例、新题或结果")
    blocked = []
    paths = set()
    for name, row in sorted(trials.items()):
        paths.add(evidence(row))
        if name == "对照":
            choice = row.get("choice")
            require(words(choice) and choice in CHOICES, "对照需记录有效的用户选择 choice")
            if choice != "本方案":
                blocked.append(f"用户选择判断为「{choice}」")
        if row.get("verified") is not True:
            blocked.append(name)
    require(len(paths) == len(TESTS), "各项观察请分别保留原始证据")
    for name, row in checks.items():
        evidence(row)
        score = row.get("score")
        require(type(score) in (int, float) and 0 <= score <= 10, "无效评分")
        if score < goal["bar"] or row.get("verified") is not True:
            blocked.append(name)
    return goal["stage"], blocked


def main(args):
    if len(args) == 3 and args[0] == "freeze":
        data = spec(args[1])
        with Path(args[2]).open("x", encoding="utf-8") as out:
            json.dump(data, out, ensure_ascii=False, indent=2)
        print("已留存原标准。把内容复制到复核记录的 against 字段。")
    elif len(args) == 3 and args[0] == "check":
        stage, blocked = check(*args[1:])
        if blocked:
            print(stage, "暂缓送验", "、".join(blocked))
            return 1
        print(stage, "记录检查通过，仍须亲自核对原件、反例和体验")
    else:
        raise ValueError("review.py freeze 目标.json 基线.json | check 基线.json 复核.json")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, TypeError) as error:
        print("暂缓", error, file=sys.stderr)
        sys.exit(2)
