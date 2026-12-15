import sqlite3
import pandas as pd

merged = pd.read_csv("labels_public.csv")
con = sqlite3.connect("project.db")
merged.to_sql("labels", con, if_exists="replace", index=False)

def q(sql):
    return pd.read_sql_query(sql, con)

# 1. Labeled images and label distribution per stratum (unweighted)
print(q("""SELECT stratum, COUNT(*) AS n,
                  SUM(text_visible) AS text_visible_n,
                  SUM(usable = 0) AS unusable_n,
                  SUM(hazard_present) AS hazard_n
           FROM labels GROUP BY stratum"""))

# 2. Overall weighted share of images where text is visible to you
print(q("""SELECT SUM(weight * text_visible) / SUM(weight) AS text_visible_share
           FROM labels"""))

# 3. Among images with visible text: weighted share where at least one caption includes it
print(q("""SELECT SUM(weight * (text_mentioned_n >= 1)) / SUM(weight) AS mentioned_share
           FROM labels WHERE text_visible = 1"""))

# 4. Same, by stratum (unweighted, each stratum is its own group)
print(q("""SELECT stratum, COUNT(*) AS n_text_visible,
                  AVG(text_mentioned_n) AS avg_captions_mentioning,
                  AVG(text_mentioned_n >= 1) AS share_any_mention
           FROM labels WHERE text_visible = 1 GROUP BY stratum"""))

# 5. Your usable rating vs the preset-caption count
print(q("""SELECT usable, COUNT(*) AS n, AVG(n_precanned) AS avg_precanned
           FROM labels GROUP BY usable"""))

# 6. Your text_visible vs the dataset's text flag
print(q("""SELECT img_text_detected, COUNT(*) AS n, AVG(text_visible) AS share_you_saw_text
           FROM labels GROUP BY img_text_detected"""))