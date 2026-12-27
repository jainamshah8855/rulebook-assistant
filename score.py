import csv, sys

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
for col in ("correct_0_or_1", "made_up_0_or_1"):
    if any(r[col] not in ("0", "1") for r in rows):
        raise SystemExit(f"Fill every {col} cell with 0 or 1 first.")
for kind in ("easy", "hard", "unanswerable", None):
    g = [r for r in rows if kind is None or r["type"] == kind]
    if g:
        c = sum(int(r["correct_0_or_1"]) for r in g)
        m = sum(int(r["made_up_0_or_1"]) for r in g)
        print(f"{kind or 'all'}: correct {c}/{len(g)}, made up {m}/{len(g)}")
