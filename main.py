import os
from pathlib import Path

ENTRY = """// First record per id wins; survivors sort by numeric id.
import { readFileSync } from "node:fs";

const rows = JSON.parse(readFileSync(0, "utf8"));
const first = new Map();
for (const row of rows) {
  if (!first.has(row.id)) first.set(row.id, row);
}
const sorted = [...first.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);
console.log(JSON.stringify(sorted));
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
