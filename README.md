![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg) ![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/cosmiklispos-design/json-cleanup-sprint/rank.svg) ![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/cosmiklispos-design/json-cleanup-sprint/reward.svg)

# JSON Cleanup Sprint

`main.py` writes the entry — a Node.js 22 standard-library program — to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (or `/output`). The program reads a
JSON array from stdin, keeps the first record for each `id` with a `Map`
(O(n)), sorts survivors by ascending numeric id with a comparison that
stays exact for safe integers including negatives, preserves every field,
and writes the JSON array to stdout.

Run: `python3 main.py`, then `node entry.txt < input.json` (save it as
`.mjs` if your Node needs the extension for ES modules).

Entry for [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).
