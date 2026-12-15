import pandas as pd
import zipfile, os

df = pd.read_pickle("df.pkl")

val = df[df["split"] == "val"]

img = (val.groupby("image_id")
          .agg(file_name=("file_name", "first"),
               img_text_detected=("img_text_detected", "first"),
               n_precanned=("is_precanned", "sum"))
          .reset_index())

img["quality_group"] = pd.cut(img["n_precanned"], bins=[-1, 0, 2, 5],
                              labels=["0", "1-2", "3-5"]).astype(str)
img["stratum"] = img["img_text_detected"].astype(str) + "_" + img["quality_group"]

print(img["stratum"].value_counts())   # population size of each stratum

PER_STRATUM = 33
parts = [g.sample(min(PER_STRATUM, len(g)), random_state=42)
         for _, g in img.groupby("stratum")]
sample = pd.concat(parts)

sample["stratum_size"] = sample["stratum"].map(img["stratum"].value_counts())
sample["n_sampled"] = sample["stratum"].map(sample["stratum"].value_counts())
sample["weight"] = sample["stratum_size"] / sample["n_sampled"]

# Shuffle so you don't label all similar images in a row
sample = sample.sample(frac=1, random_state=1).reset_index(drop=True)
sample.to_csv("sample_meta.csv", index=False)
print(len(sample))

caps = (val[val["image_id"].isin(sample["image_id"])]
          .sort_values("id_ann")
          .groupby("image_id")["caption"].apply(list))

sheet = sample[["image_id", "file_name"]].copy()
for i in range(5):
    sheet[f"caption_{i+1}"] = sheet["image_id"].map(lambda x: caps[x][i])

for col in ["usable", "text_visible", "text_mentioned_n",
            "hazard_present", "hazard_mentioned_n", "notes"]:
    sheet[col] = ""

sheet.to_csv("labeling_sheet.csv", index=False, encoding="utf-8-sig")

# extract the images from the zip file

wanted = set(sample["file_name"])
os.makedirs("sample_images", exist_ok=True)

with zipfile.ZipFile("val.zip") as z:
    for name in z.namelist():
        base = os.path.basename(name)
        if base in wanted:
            with z.open(name) as src, open(os.path.join("sample_images", base), "wb") as dst:
                dst.write(src.read())

print(len(os.listdir("sample_images")))   # should equal len(sample)