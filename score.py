from eval_set import EVAL_SET
from query import search, CUTOFF
import time
from answer import answer, NOT_FOUND

found = 0
total = 0
cutoff_ok = 0
final_ok = 0

for q in EVAL_SET:
    hits = search(q["question"])
    pages = [h["page"] for h in hits]
    best = hits[0]["similarity"]

    passed = best >= CUTOFF
    if passed == q["answerable"]:
        cutoff_ok += 1

    hit = bool(set(pages) & set(q["expected_pages"]))
    if q["answerable"]:
        total += 1
        if hit:
            found += 1

    print(f"{best:.2f} passed={passed} found={hit} {q['question']}")
    reply = answer(q["question"])
    refused = reply.strip() == NOT_FOUND
    if refused != q["answerable"]:
        final_ok += 1
    print("   ", reply, "\n")
    time.sleep(5)

print(f"Right page in the top 5: {found}/{total}")
print(f"Cutoff decides correctly: {cutoff_ok}/{len(EVAL_SET)}")
print(f"Answered or refused correctly: {final_ok}/{len(EVAL_SET)}")