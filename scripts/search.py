#!/usr/bin/env python3
"""jp-ui-ux search tool: local CSV search, no network, stdlib only."""
import argparse, csv, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAINS = {
    "jp-typography": "jp-typography.csv",
    "jp-text": "jp-text-rules.csv",
    "jp-forms": "jp-forms.csv",
    "jp-copy": "jp-copy.csv",
}

def load(domain):
    path = os.path.join(BASE, "data", DOMAINS[domain])
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def score(row, terms):
    text = " ".join(str(v) for v in row.values()).lower()
    return sum(text.count(t) for t in terms)

def main():
    ap = argparse.ArgumentParser(description="Search jp-ui-ux design data")
    ap.add_argument("query")
    ap.add_argument("--domain", choices=list(DOMAINS) + ["all"], default="all")
    ap.add_argument("-n", type=int, default=5)
    args = ap.parse_args()
    terms = [t.lower() for t in args.query.split() if t.strip()]
    domains = list(DOMAINS) if args.domain == "all" else [args.domain]
    total = 0
    for d in domains:
        rows = [(score(r, terms), r) for r in load(d)]
        rows = [(s, r) for s, r in rows if s > 0]
        rows.sort(key=lambda x: -x[0])
        if not rows:
            continue
        print(f"\n## jp-ui-ux Search Results\n**Domain:** {d} | **Query:** {args.query} | **Found:** {len(rows)} results")
        for i, (s, r) in enumerate(rows[: args.n], 1):
            total += 1
            print(f"\n### Result {i}")
            for k, v in r.items():
                if v:
                    print(f"- **{k}:** {v}")
    if total == 0:
        print("No matches. Retry once with a narrower query or an explicit --domain.")
        sys.exit(2)

if __name__ == "__main__":
    main()
