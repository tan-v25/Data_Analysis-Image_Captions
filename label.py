import pandas as pd

labels = pd.read_excel("labeling_sheet.xlsx")   # or pd.read_csv("labeling_sheet.csv")
meta = pd.read_csv("sample_meta.csv")

print("rows:", len(labels), "| unique image_ids:", labels["image_id"].nunique())

# Allowed values
print(labels["usable"].value_counts(dropna=False))
print(labels["text_visible"].value_counts(dropna=False))
print(labels["hazard_present"].value_counts(dropna=False))
print("Sum of hazardous conditions:", labels["hazard_present"].sum())

# Mention counts: must be 0-5, and filled exactly when the "present" column is 1
for pres, ment in [("text_visible", "text_mentioned_n"),
                   ("hazard_present", "hazard_mentioned_n")]:
    labels[ment] = pd.to_numeric(labels[ment], errors="coerce")
    bad_range = labels[ment].notna() & ~labels[ment].between(0, 5)
    missing = (labels[pres] == 1) & labels[ment].isna()
    extra = (labels[pres] == 0) & labels[ment].notna()
    print(ment, "| out of range:", bad_range.sum(),
          "| missing:", missing.sum(), "| filled when not present:", extra.sum())

# Save only IDs + your labels (no captions), joined to the sampling info
label_cols = ["image_id", "usable", "text_visible", "text_mentioned_n",
              "hazard_present", "hazard_mentioned_n", "notes"]
merged = meta.merge(labels[label_cols], on="image_id", how="inner")
print("merged rows:", len(merged))
merged.to_csv("labels_merged.csv", index=False)

'''row = labels[(labels["hazard_present"] == 1) & labels["hazard_mentioned_n"].isna()]
print(row[["image_id", "file_name", "hazard_present", "hazard_mentioned_n", "notes"]])'''
print("Sum of hazardous conditions:", labels["hazard_present"].sum())