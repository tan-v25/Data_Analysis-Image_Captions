import json
import pandas as pd
path = "annotations/VizWiz_dataset"

def load_split(path, split_name):
    with open(path) as f:
        data = json.load(f)
    images = pd.DataFrame(data["images"])
    anns = pd.DataFrame(data["annotations"])
    # Both tables have text_detected, so rename to avoid a clash
    images = images.rename(columns={"text_detected": "img_text_detected"})
    anns = anns.rename(columns={"text_detected": "ann_text_detected"})
    df = anns.merge(images[["id", "file_name", "img_text_detected"]],
                    left_on="image_id", right_on="id",
                    suffixes=("_ann", "_img"))
    df["split"] = split_name
    return df

df = pd.concat([load_split(f"{path}/train.json", "train"),
                load_split(f"{path}/val.json", "val")],
               ignore_index=True)
print(df.shape)
print(df.head())
print(df.isna().sum())
print(df["is_rejected"].value_counts())
print(df["is_precanned"].value_counts())
print(df["ann_text_detected"].value_counts())
print(df.groupby("split")["image_id"].nunique())
print(df[df["is_precanned"]]["caption"].value_counts().head(10))
print(df[df["is_rejected"]]["caption"].head(10).tolist())

df["n_words"] = df["caption"].str.split().str.len()

print(df["n_words"].describe())
print(df.groupby("split")["n_words"].mean())
print(df.groupby("ann_text_detected")["n_words"].mean())
img_level = df.drop_duplicates("image_id")
print(img_level.groupby("split")["img_text_detected"].mean())

quality = (df.groupby("image_id")["is_precanned"].sum()
             .rename("n_precanned").reset_index())
print(quality["n_precanned"].value_counts().sort_index())
print(pd.crosstab(df["is_precanned"], df["is_rejected"]))
print(df.sort_values("n_words", ascending=False)[["caption", "n_words"]].head(3))

img = df.drop_duplicates("image_id")[["image_id", "img_text_detected", "split"]]
img = img.merge(quality, on="image_id")

print(pd.crosstab(img["n_precanned"], img["img_text_detected"], normalize="index"))
print(img.groupby("img_text_detected")["n_precanned"].mean())

# data cleaning
clean = df[(~df["is_rejected"]) & (~df["is_precanned"])].copy()
clean["cap_lower"] = clean["caption"].str.lower()

categories = {
    "text": r"\b(?:says|reads|written|label|text|sign|words?)\b",
    "color": r"\b(?:red|blue|green|yellow|black|white|brown|gray|grey|orange|pink|purple)\b",
    "person": r"\b(?:man|woman|men|women|person|people|child|children|boy|girl|lady|kid|kids|someone|somebody)\b(?!['’]s)",
    "hazard": r"\b(?:stairs?|staircase|cars?|street|road|knife|knives|stove|oven|fire|broken glass|pills)\b|\bpill\b(?!\s+(?:bottles?|container|box|case|organizer))",
}

for name, pattern in categories.items():
    clean[name] = clean["cap_lower"].str.contains(pattern, regex=True)

print(len(clean))
print(clean[list(categories)].mean())

# matched captions - keywords of the category found in the caption
sample = clean[clean["hazard"]].sample(20, random_state=53)
print(sample["caption"].tolist())

# ---- Check 2: text mentions missed by the text keywords ----
unmatched = clean[(clean["img_text_detected"]) & (~clean["text"])]
print("Captions on text-flagged images with no text keyword:", len(unmatched))

# Print one per line so they are easier to read
for cap in unmatched["caption"].sample(20, random_state=7).tolist():
    print("-", cap)

# ---- Check 3: image-level shares ----
for name in ["text", "color", "person", "hazard"]:
    per_img = clean.groupby("image_id")[name].any()
    print(name, round(per_img.mean(), 4))

print("Images with at least one clean caption:", clean["image_id"].nunique())

df.to_pickle("df.pkl")