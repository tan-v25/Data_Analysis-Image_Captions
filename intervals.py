import numpy as np
import pandas as pd

df = pd.read_csv("labels_public.csv")
df["unusable"] = (df["usable"] == 0).astype(int)
df["any_mention"] = (df["text_mentioned_n"] >= 1).astype(int)  # only used where text_visible == 1

def wmean(d, col):
    return (d["weight"] * d[col]).sum() / d["weight"].sum()

def estimates(d):
    tv = d[d["text_visible"] == 1]
    return {
        "text_visible_share": wmean(d, "text_visible"),
        "unusable_share": wmean(d, "unusable"),
        "any_mention_given_text": wmean(tv, "any_mention"),
        "avg_captions_mentioning_given_text": wmean(tv, "text_mentioned_n"),
    }

point = estimates(df)

B = 5000
rng = np.random.default_rng(42)
groups = [g.reset_index(drop=True) for _, g in df.groupby("stratum")]

draws = []
for _ in range(B):
    parts = [g.iloc[rng.integers(0, len(g), len(g))] for g in groups]
    draws.append(estimates(pd.concat(parts)))
draws = pd.DataFrame(draws)

rows = []
for name, val in point.items():
    lo, hi = np.percentile(draws[name], [2.5, 97.5])
    rows.append({"estimate": name, "point": round(val, 3),
                 "ci_low": round(lo, 3), "ci_high": round(hi, 3)})
print(pd.DataFrame(rows))