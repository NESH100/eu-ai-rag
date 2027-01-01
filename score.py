from eval_set import EVAL_SET
from query import search

found = 0
total = 0

for q in EVAL_SET:
    if not q["answerable"]:
        continue
    total += 1
    hits = search(q["question"])
    pages = [h["page"] for h in hits]
    hit = bool(set(pages) & set(q["expected_pages"]))
    if hit:
        found += 1
    print(hit, pages, q["question"])

print(f"Right page in the top 5: {found}/{total}")