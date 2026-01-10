import os
import argparse
import csv

from ingest import ingest
from claims import extract_claims
from retrieve import retrieve_for_claim
from judge import judge
from aggregate import aggregate


def main(data_dir, out):
    novels = ingest(os.path.join(data_dir, "novels"))
    results = []

    backstories_dir = os.path.join(data_dir, "backstories")

    for sid, novel_text in novels.items():
        print(f"\n🧠 Processing Story ID: {sid}")

        backstory_path = os.path.join(backstories_dir, f"{sid}.txt")
        if not os.path.exists(backstory_path):
            print(f"⚠️ Backstory missing for {sid}, skipped.")
            continue

        with open(backstory_path, "r", encoding="utf-8") as f:
            backstory = f.read()

        claims = extract_claims(backstory)
        judgments = []

        for c in claims:
            exists = retrieve_for_claim(novel_text, c)
            judgments.append(judge(exists))
            if not exists:
                break

        pred = aggregate(judgments)

        if pred == 1:
            print(f"✅ NO CONTRADICTION in {sid}")
            rationale = "No conflicting constraints"
        else:
            print(f"❌ CONTRADICTION FOUND in {sid}")
            rationale = "Contradiction found"

        results.append({
            "story_id": sid,
            "prediction": pred,
            "rationale": rationale
        })

    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["story_id", "prediction", "rationale"])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n📄 Results saved to {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    main(args.data_dir, args.out)
