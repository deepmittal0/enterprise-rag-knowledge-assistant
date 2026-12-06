import argparse
import re
import math
from collections import Counter
DOCS={"policy":"Refunds require proof of purchase and must be requested within 30 days.",
      "access":"Reset your password through the identity portal. Contact IT for locked accounts.",
      "incident":"Report critical outages to the incident manager and document the affected service.",
      "privacy":"Do not share customer identifiers in public channels. Report suspected exposure."}
def tokens(text: str): return Counter(re.findall(r"[a-z0-9]+",text.lower()))
def similarity(a,b):
    return sum(v*b[k] for k,v in a.items())/(math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())) or 1)
def retrieve(query: str, docs=DOCS, k: int=3):
    if k<1: raise ValueError("k must be positive")
    q=tokens(query)
    ranked=sorted(((similarity(q,tokens(v)),n,v) for n,v in docs.items()),key=lambda r:(-r[0],r[1]))
    return [(n,v,s) for s,n,v in ranked[:k] if s>0]
def answer(query: str):
    hits=retrieve(query,k=1)
    return f"{hits[0][1]} [source: {hits[0][0]}]" if hits else "No matching evidence; escalate to a reviewer."
def main():
    p=argparse.ArgumentParser()
    p.add_argument("query")
    print(answer(p.parse_args().query))
if __name__=="__main__": main()
