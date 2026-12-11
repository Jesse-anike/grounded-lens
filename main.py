from __future__ import annotations
import argparse,json,re
from pathlib import Path
STOP={"the","a","an","and","or","to","of","in","is","are","was","were","it","for","on","with","as","by","be","this","that"}
def words(s): return {w for w in re.findall(r"[a-z0-9]+",s.lower()) if w not in STOP and len(w)>2}
def split_sentences(text): return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if s.strip()]
def evaluate(answer: str, sources: list[str], threshold=.18) -> dict:
 evidence=[words(s) for s in sources]; rows=[]
 for sentence in split_sentences(answer):
  terms=words(sentence); scores=[len(terms & src)/len(terms) if terms else 0 for src in evidence]
  best=max(scores,default=0); idx=scores.index(best) if scores else None
  rows.append({"sentence":sentence,"overlap":round(best,3),"best_source_index":idx,"supported_by_heuristic":best>=threshold})
 n=len(rows); return {"sentence_count":n,"supported_count":sum(x["supported_by_heuristic"] for x in rows),"coverage":round(sum(x["supported_by_heuristic"] for x in rows)/n,3) if n else 0,"sentences":rows,"method":"lexical term overlap; not semantic entailment or factual verification"}
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); c=s.add_parser("check"); c.add_argument("file"); c.add_argument("--threshold",type=float,default=.18); a=p.parse_args(); data=json.loads(Path(a.file).read_text()); print(json.dumps(evaluate(data["answer"],data["sources"],a.threshold),indent=2))
if __name__=="__main__":main()
