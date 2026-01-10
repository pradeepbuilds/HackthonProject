import os, argparse, pandas as pd
from ingest import ingest
from claims import extract_claims
from retrieve import retrieve_for_claim
from judge import judge
from aggregate import aggregate
def main(data_dir, out):
table = ingest(os.path.join(data_dir,'novels'))
results = []
4
for fn in os.listdir(os.path.join(data_dir,'backstories')):
sid = fn.replace('.txt','')
back =
open(os.path.join(data_dir,'backstories',fn),'r',encoding='utf-8').read()
claims = extract_claims(back)
judgments = []
for c in claims:
excerpts = retrieve_for_claim(table.select(lambda r:
r.story_id==sid), c)
judgments.append(judge(c, excerpts))
pred = aggregate(judgments)
rationale = 'Contradiction found' if pred==0 else 'No conflicting
constraints'
results.append(dict(story_id=sid, prediction=pred, rationale=rationale))
pd.DataFrame(results).to_csv(out, index=False)
if __name__=='__main__':
ap = argparse.ArgumentParser()
ap.add_argument('--data_dir', required=True)
ap.add_argument('--out', required=True)
args = ap.parse_args()
main(args.data_dir, args.out)