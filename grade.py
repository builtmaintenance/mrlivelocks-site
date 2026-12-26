#!/usr/bin/env python3
"""Fill in results for pending plays in plays.json. It can do nothing else.

Usage: python3 grade.py results.json YYYY-MM-DD
results.json: [{"date","league","away","home","pick","away_score":20,"home_score":24,"close":1.5}]
"close" is the closing line for the picked side; leave it out if not found.
The grade is worked out here from the score and the posted line.
"""
import json, re, sys

def main(results_path, today, path="plays.json"):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", today):
        sys.exit("bad date")
    data = json.load(open(path, encoding="utf-8"))
    key = lambda p: tuple(p[k] for k in ("date", "league", "away", "home", "pick"))
    done = set()
    for r in json.load(open(results_path, encoding="utf-8")):
        hits = [p for p in data["plays"] if key(p) == key(r)]
        if len(hits) != 1:
            sys.exit(f"no single match on the site for {key(r)}; nothing written")
        p = hits[0]
        if p["result"] != "pending" or key(p) in done:
            sys.exit(f"already graded: {key(r)}; nothing written")
        if p["date"] > today:
            sys.exit(f"game is in the future: {key(r)}; nothing written")
        if p["pick"] not in (p["away"], p["home"]):
            sys.exit(f"pick is not one of the teams: {key(r)}; nothing written")
        a, h = r["away_score"], r["home_score"]
        if type(a) is not int or type(h) is not int or min(a, h) < 0 or a == h == 0:
            sys.exit(f"bad score: {key(r)}; nothing written")
        mine, theirs = (a, h) if p["pick"] == p["away"] else (h, a)
        m = mine - theirs + p["line"]
        p["result"] = "win" if m > 0 else "loss" if m < 0 else "push"
        p["score"] = f"{max(a, h)}–{min(a, h)}"
        if isinstance(r.get("close"), (int, float)) and "close" not in p:
            p["close"] = r["close"]
        done.add(key(p))
        print(p["result"].upper(), p["pick"], p["line"], p["score"])
    if done:
        data["updated"] = today
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")

if __name__ == "__main__":
    main(*sys.argv[1:3])
