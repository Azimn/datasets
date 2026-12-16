"""Structural validation of provisional corpus and exports (not quality evaluation)."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent

def read(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def main():
    records = read(ROOT / "corpus/candidates.jsonl")
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    ids, groups, answers = set(), {}, set()
    for r in records:
        assert r["id"] not in ids, r["id"]
        ids.add(r["id"])
        assert r["split"] in ("train", "validation")
        assert groups.setdefault(r["family"], r["split"]) == r["split"]
        assert r["source"]["commit"] and r["source"]["blob"] and r["source"]["line"] > 0
        msgs = r["messages"]
        assert len(msgs) >= 3 and len(msgs) % 2 == 1
        assert [m["role"] for m in msgs] == ["system"] + ["user", "assistant"] * ((len(msgs)-1)//2)
        assert all(isinstance(m["content"], str) and m["content"].strip() for m in msgs)
        answer = " ".join(msgs[-1]["content"].lower().split())
        assert answer not in answers, r["id"]
        answers.add(answer)
    for split in ("train", "validation"):
        expected = [{"messages": r["messages"]} for r in records if r["split"] == split]
        assert read(ROOT / f"exports/{split}.jsonl") == expected
        assert len(expected) == manifest["stats"][split]
    assert len(records) == manifest["stats"]["records"]
    print(f"Validated {len(records)} candidate records: {dict(Counter(r['split'] for r in records))}")

if __name__ == "__main__":
    main()
