"""在冻结的同一组模拟问句上比较两批意图标签。"""
import json
from collections import Counter
from pathlib import Path


def compare(rows):
    counts = Counter()
    issues = []
    seen = set()
    for row in rows:
        key = row["id"]
        if key in seen:
            raise ValueError("样本编号重复")
        seen.add(key)
        previous, current = row.get("before"), row.get("after")
        target = row["label"]
        if current is None:
            status = "缺答"
        elif previous == target and current != target:
            status = "退化"
        elif previous != target and current == target:
            status = "改善"
        elif current == target:
            status = "稳定正确"
        else:
            status = "持续错误"
        counts[status] += 1
        if status != "稳定正确":
            issues.append((key,status))
    return dict(counts),issues


if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("samples.json").read_text(encoding="utf8"))
    print(json.dumps(compare(data),ensure_ascii=False,indent=2))
