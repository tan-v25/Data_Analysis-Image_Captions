import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("charts", exist_ok=True)
df = pd.read_csv("labels_public.csv")

# ---------- Chart 1: my usable rating vs. preset captions ----------
g = df.groupby("usable")["n_precanned"].agg(["mean", "count"]).reset_index()
labels = {0: "0\n(can't tell)", 1: "1\n(general object)", 2: "2\n(specific object)"}

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar([labels[u] for u in g["usable"]], g["mean"], color="#4C78A8")
for bar, n in zip(bars, g["count"]):
    ax.annotate(f"n={n}", (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                ha="center", va="bottom", fontsize=9)
ax.set_xlabel("My usable rating")
ax.set_ylabel("Average preset captions (of 5)")
ax.set_title("Images I rated less usable got more\n'quality issues' captions")
ax.set_ylim(0, 5)
fig.text(0.01, 0.01, "Unweighted; describes my 198 sampled images only.", fontsize=7)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("charts/chart1_usable_vs_preset.png", dpi=150)
plt.close(fig)

# ---------- Chart 2: captions mentioning text, by stratum ----------
order = ["True_0", "True_1-2", "True_3-5"]
tv = df[(df["text_visible"] == 1) & (df["stratum"].isin(order))]
s = tv.groupby("stratum")["text_mentioned_n"].agg(["mean", "count"]).reindex(order)

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(order, s["mean"], color="#59A14F")
for bar, n in zip(bars, s["count"]):
    ax.annotate(f"n={n}", (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                ha="center", va="bottom", fontsize=9)
ax.set_xlabel("Stratum (dataset text flag _ preset captions)")
ax.set_ylabel("Avg captions (of 5) including the text")
ax.set_title("When I could see text, fewer captions included it\nas image quality fell")
ax.set_ylim(0, 5)
fig.text(0.01, 0.01, "Unweighted; only images where I saw text. n=7 for True_3-5 is small.",
         fontsize=7)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("charts/chart2_text_mentions_by_stratum.png", dpi=150)
plt.close(fig)

# ---------- Chart 3: weighted estimates with 95% intervals ----------
# Values copied from the intervals.py output. Update them if you rerun it.
est = pd.DataFrame({
    "name":  ["Images where I saw text",
              "Images I rated unusable",
              "Text-visible images where\nat least 1 caption includes it"],
    "point": [0.515, 0.082, 0.914],
    "lo":    [0.434, 0.063, 0.825],
    "hi":    [0.587, 0.102, 0.984],
})
y = np.arange(len(est))[::-1]
xerr = [est["point"] - est["lo"], est["hi"] - est["point"]]

fig, ax = plt.subplots(figsize=(7, 4))
ax.errorbar(est["point"], y, xerr=xerr, fmt="o", color="#E15759",
            capsize=4, markersize=6)
for xi, yi, p in zip(est["point"], y, est["point"]):
    ax.annotate(f"{p:.0%}", (xi, yi), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=9)
ax.set_yticks(y)
ax.set_yticklabels(est["name"])
ax.set_xlim(0, 1)
ax.set_xlabel("Estimated share (95% interval)")
ax.set_title("Weighted estimates for the validation split")
fig.text(0.01, 0.01, "Stratified bootstrap, 5,000 resamples, seed 42. "
         "Sampling noise only; excludes labeling subjectivity.", fontsize=7)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("charts/chart3_weighted_estimates.png", dpi=150)
plt.close(fig)

print("Saved charts to ./charts")