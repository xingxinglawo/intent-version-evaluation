import json
from pathlib import Path
from evaluate import compare
rows=json.loads(Path(__file__).with_name("samples.json").read_text(encoding="utf8"))
counts,issues=compare(rows)
assert counts=={"稳定正确":1,"改善":1,"退化":1,"缺答":1,"持续错误":1} and len(issues)==4
try:
    compare(rows+rows[:1])
except ValueError:
    pass
else:
    raise AssertionError("duplicate sample")
print("PASS: five sample pairs, five distinct outcomes; duplicate identifiers rejected")
