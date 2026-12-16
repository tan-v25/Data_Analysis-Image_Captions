# Image Captions of Photos Taken by Visually Impaired People: A Data Analysis

## Purpose
This project analyzes human-written captions for images taken by people who are visually impaired,
to understand what captions typically mention and where they may fall short for an
audio-description use case.
It is an analysis project. No machine-learning model was trained or evaluated.

## Summary of Findings
All estimates describe the **validation split only** (7,750 images) and rest on my own
labels of 198 sampled images. Intervals are 95% stratified-bootstrap intervals and
reflect sampling noise only, not the subjectivity of my labels.

- I could see readable text in an estimated **51.5%** of validation images
  (interval 43.4% to 58.7%).
- I rated an estimated **8.2%** of images as unusable, meaning I could not tell what the
  main object was (interval 6.3% to 10.2%).
- Among images where I could see text, at least one of the 5 captions included some of
  it in an estimated **91.4%** of images (interval 82.5% to 98.4%).
- On those images, an estimated **3.06 of 5** captions included the text on average
  (interval 2.57 to 3.53). So about 2 of 5 captions typically did not include it.
  This is consistent with the idea that a tool that reliably reads text aloud could add
  value, but it is a hypothesis, not a finding about what blind users need.
- Images I rated less usable received more of the dataset's preset
  "quality issues" captions (see Chart 1), which supports my ratings.
- Only 4 of 198 sampled images contained a hazard under my definition, which is too few
  to draw conclusions about how captions describe hazards.

## Data
- **Dataset:** VizWiz-Captions, train and validation splits loaded; the manual
  labeling sample is drawn from the **validation split only**. The test split has
  hidden captions and was not used.
- **Source and citation:** [VizWiz-Captions Dataset](https://vizwiz.org/tasks-and-datasets/image-captioning/) — Gurari, D., Zhao, Y., Zhang, M., & Bhattacharya, N. (2020). *Captioning Images Taken by People Who Are Blind*. European Conference on Computer Vision (ECCV).
- **License:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
- **Changes made:** Annotations were merged, filtered, and summarized by me.
  A stratified random sample of validation images was labeled by me.
- **Who wrote the captions:** Paid crowdworkers, per the dataset documentation,
  not the people who took the photos. Findings describe the captions, not what
  blind users need.
- **Not included in this repo:** Annotation files, images, and derived files that
  contain captions are not republished. Download them from the source. Images may
  contain private information.

## Dataset Size (verified from the files)
| Split | Images | Captions |
|---|---|---|
| train | 23,431 | 117,155 |
| val | 7,750 | 38,750 |
| total | 31,181 | 155,905 |

Every image has exactly 5 captions.

## Data Fields and Cleaning
- `is_precanned`: All 20,326 captions with this flag are the identical sentence:
  "Quality issues are too severe to recognize visual content", as per the dataset documentation.
  It is treated as the preset quality-issue caption.
- `is_rejected`: 4,132 captions. As per the dataset documentation, these are spam captions.
Samples looked like low-quality or
  instruction-like text. These were excluded from keyword analysis.
- The two flags overlap but are different: 2,273 captions are both, 18,053 are
  precanned only, 1,859 are rejected only.
- Precanned captions were excluded from keyword analysis but used in the
  image-quality analysis.
- After excluding both flags, 133,720 captions remain, covering 30,408 images.
  The other 773 images have no clean captions and are excluded from keyword results.
- The 5 captions per image are not independent, so image-level claims are
  computed per image.

## Exploratory Analysis (full train + val data)

### Caption length (all 155,905 captions)
- Mean:11.6 words 
- Median 10 words 
- Middle 50% between 9 and 13
- Minimum 6 words, Maximum 155 words (an outlier that appears to transcribe on-screen text)
Train and val are nearly identical. Captions on text-flagged images are about half a word longer on average
(11.8 vs. 11.3).

### Text in images (dataset flag)
The dataset's image-level flag marks text as present when at least 3 of 5 workers
said so. By that flag, 62.7% of train images and 64.7% of val images contain text.
This is the dataset's crowdsourced flag.

### Image quality (preset captions)
10,208 of 31,181 images (about a third) have at least one preset quality-issue
caption. 723 images have all five captions as the preset.

| Preset captions (of 5) | Images | Share flagged as containing text |
|---|---|---|
| 0 | 20,973 | approx. 72% |
| 1 | 5,419 | approx. 61% |
| 2 | 1,904 | approx. 47% |
| 3 | 1,164 | approx. 25% |
| 4 | 998 | approx. 11% |
| 5 | 723 | approx. 3% |

Images with more preset captions were much less likely to be flagged as containing
text. This shows an association only. It may reflect unusable images, or the two
flags may not be independent. This data alone is insufficient to conclude.

### Keyword frequency in clean captions
Keyword lists are my own rough choices and are approximations,
not validated measures.

| Category | Share of captions | Share of images (with at least 1 match) |
|---|---|---|
| color | 41.4% | 79.8% |
| text | 8.9% | 26.3% |
| person | 7.7% | 19.2% |

Image-level shares are of the 30,408 images with at least one clean caption.

**Validation of keyword lists (20 random matched captions per category, read by me):**
- text: 17 of 20 genuine
- color: 19 of 20 genuine
- person: 16 of 20 genuine
  
**Text keywords undercount text mentions.** Among 79,316 clean captions on
text-flagged images with no text keyword, I read 20 at random (random_state=7). About 9 of 20
still included visible text from the item (for example a brand or product name).
With only 20 captions this estimate is rough. The 8.9% and 26.3%
figures are therefore lower bounds and should not be compared directly with the
63-65% text flag. For this reason the main text analysis uses manual labeling instead.

**Hazard keywords failed.** Matches were frequently non-hazards (car logos, "car wash",
"stove-top" food), and my own pattern also matched "bottle of pills", which breaks my
labeling rule. No keyword hazard figure is reported.

## Manual Labeling

### Sampling design
- **Population:** the 7,750 validation images.
- **Strata:** dataset text flag (true/false) crossed with number of preset captions
  (0, 1-2, 3-5), giving 6 strata. Stratum names read `<text flag>_<preset group>`,
  for example `True_3-5` = dataset says text, 3 to 5 of 5 annotators gave the preset.
- **Sample:** 33 images per stratum, 198 total, drawn with `random_state=42`, then
  shuffled (`random_state=1`).

| Stratum (text flag _ preset group) | Images in val | Sampled |
|---|---|---|
| True_0 | 3,851 | 33 |
| False_0 | 1,371 | 33 |
| True_1-2 | 1,050 | 33 |
| False_1-2 | 727 | 33 |
| False_3-5 | 634 | 33 |
| True_3-5 | 117 | 33 |

- Small strata are oversampled, so **val-wide estimates are weighted**
  (weight = stratum size / number sampled). Unweighted figures describe only my
  198 images or a single stratum. Each stratum has only 33 images, so within-stratum
  results are rough.
- The dataset's text flag and preset count were hidden in the labeling sheet so they
  would not bias my judgment, and were joined back after labeling.
- For each image I judged the image first (`usable`, `text_visible`, `hazard_present`),
  then read the captions.

### Label definitions (fixed before labeling)
| Column | Values | Rule |
|---|---|---|
| `usable` | 2 / 1 / 0 |  2: I can tell what the main object is, including what it specifically is; 1: I can tell the general kind of object, but not what it specifically is; 0: I cannot tell what the main object is.|
| `text_visible` | 1 / 0 | Any readable text is visible to me in the image, including brand names, product names, numbers, and words on screens |
| `text_mentioned_n` | 0-5 | Number of the 5 captions that include actual text from the image (blank if `text_visible` = 0) |
| `hazard_present` | 1 / 0 | A real, physical hazard from the list below is in the scene |
| `hazard_mentioned_n` | 0-5 | Number of captions mentioning that hazard (blank if `hazard_present` = 0) |
| `notes` (not published) | text | Anything unusual, including privacy concerns |

### Rules
- Brand names count as visible text.
- If a caption names a brand, I count it as a text mention, only if the image contains the brand name as readable text, and    not if the writer only recognized the packaging.
- The preset caption "Quality issues are too severe to recognize visual content."
  never counts as a text mention or a hazard mention.
- A hand is not a person mention unless the caption mainly describes the hand.
- A keyword match counts only when the keyword is relevant to the category.

### Hazard list
A hazard counts only if it is a real, physical hazard in the scene:
1. Stairs, steps, or drop-offs
2. Vehicles or roadways
3. Knives, blades, or other sharp tools
4. Active heat or flame (lit burner, open flame, visibly hot item)
5. Loose pills or medication outside a container
6. Broken glass or spilled liquid on the floor
7. Exposed electrical hazards (frayed cords, exposed wiring)

Not counted: pictures or toys of hazards (a car on a box label), closed containers
of pills or chemicals, unlit stoves and ovens. 
If I cannot tell, I mark 0 and note it.
This list is my own choice, not a validated standard.
Note: Appliances (toaster, kettle, iron, microwave) count only when visibly active or showing an exposed electrical problem.

## Results

### Label counts in my sample (unweighted, 198 images)
| Stratum | Images | Text visible | Unusable | Hazard |
|---|---|---|---|---|
| False_0 | 33 | 2 | 0 | 3 |
| False_1-2 | 33 | 1 | 3 | 1 |
| False_3-5 | 33 | 0 | 23 | 0 |
| True_0 | 33 | 26 | 0 | 0 |
| True_1-2 | 33 | 26 | 2 | 0 |
| True_3-5 | 33 | 7 | 17 | 0 |
| **Total** | 198 | 62 | 45 | 4 |

The sample deliberately over-includes unclear images, so these totals are **not**
val-wide shares (for example, 45 of 198 unusable is a fact about the sample; the
weighted val-wide estimate is 8.2%).

### Val-wide estimates (weighted, with 95% intervals)
| Estimate | Point | 95% interval |
|---|---|---|
| Images where I saw text | 51.5% | 43.4% to 58.7% |
| Images I rated unusable | 8.2% | 6.3% to 10.2% |
| Text-visible images where at least 1 caption includes the text | 91.4% | 82.5% to 98.4% |
| Avg captions (of 5) including the text, given visible text | 3.06 | 2.57 to 3.53 |

Method: stratified bootstrap (resampling within strata), 5,000 resamples, seed 42,
percentile intervals. The "given text" rows rest on 62 images, 26 of which are in the
highest-weight stratum, so their intervals are approximate and the upper end of the
91.4% interval should not be leaned on. "At least one of five captions" is a lenient
bar, and brand names count as mentions under my rules.

![Weighted estimates](charts/chart3_weighted_estimates.png)

### Text mentions by stratum (unweighted, images where I saw text)
| Stratum | Images with visible text | Avg captions (of 5) including it | At least 1 caption |
|---|---|---|---|
| True_0 | 26 | 3.35 | 24 of 26 |
| True_1-2 | 26 | 2.35 | 24 of 26 |
| True_3-5 | 7 | 1.00 | 6 of 7 |
| False_0 | 2 | 1.00 | 1 of 2 |
| False_1-2 | 1 | 1.00 | 1 of 1 |

Whether at least one caption included the text looks similar across the larger strata,
but the number of captions that included it falls as image quality gets worse.
True_3-5 has only 7 images, so treat it as an anecdote. False_0 and False_1-2 have too
few images to say anything beyond the counts.

![Text mentions by stratum](charts/chart2_text_mentions_by_stratum.png)

### My `usable` rating vs. the preset-caption count (unweighted)
| My rating | Images | Avg preset captions (of 5) |
|---|---|---|
| 0 (can't tell) | 45 | 3.58 |
| 1 (general object) | 62 | 1.94 |
| 2 (specific object) | 91 | 0.52 |

Images I could not make out are the ones most annotators gave up on. This is
independent evidence that my ratings measure something real.

![Usable vs preset](charts/chart1_usable_vs_preset.png)

### My text label vs. the dataset's text flag (unweighted)
| Dataset flag | Images | Images where I saw text |
|---|---|---|
| False | 99 | 3 |
| True | 99 | 59 |

I rarely saw text where the crowd said none. Where the crowd said text was present, I
saw it in 59 of 99 images and disagreed on 40. I have not yet investigated why
Of 40 sampled images where the dataset flagged text but I did not, 26 were in True_3-5 (17 rated unusable, 9 rated general-object-only) and 14 were in True_0 or True_1-2. I reviewed 28 of the 40: all 14 from True_0 and True_1-2, all 9 True_3-5 images rated 1, and a random 5 of the 17 rated unusable (seed 42). 
Reasons: 16 too unclear or dark to read text, 11 text present but tiny or partial and judged not readable, 1 no text visible, and 0 where I now saw readable text I had missed. The 12 unreviewed unusable images were not checked. The review was done knowing the crowd's flag, so it may be biased toward agreement. My text_visible label applies a strict readability standard, so my 51.5% estimate may be conservative compared with the crowd flag.

### Hazards
Only 4 of 198 sampled images contained a hazard (3 in False_0, 1 in False_1-2), fewer
than the roughly 10 needed for a meaningful comparison. No percentage is reported.
Of the 4 hazard images, 2 had 2 of 5 captions mentioning the hazard and 2 had 3 of 5. None had zero mentions. With only 4 images, this says nothing about how well captions describe hazards in general.
The data cannot support conclusions about how well captions describe hazards.

## Reliability
A second person independently labeled 20 images (3 per stratum plus 2 extra, random seed 7) for usable, text_visible, and hazard_present only, using my written definitions. We agreed on 13 of 20 for usable (Cohen's kappa 0.43), 18 of 20 for text_visible (kappa 0.80), and 19 of 20 for hazard_present. All 7 usable disagreements were one level apart, with the boundaries between levels 0 and 1 and between 1 and 2 least consistent. In both text_visible disagreements the second labeler saw text that I did not, consistent with my stricter readability threshold. The second labeler marked a hazard in one image where I marked none. With only 20 images this is a rough check, and kappa values are imprecise. Caption-mention counts were labeled by me alone and have no reliability check.

## SQL Analysis
Labels and sampling metadata were loaded into SQLite (`project.db`) and queried with
SQL for per-stratum counts, weighted shares (SUM(weight * value) / SUM(weight)),
text-mention rates, and the cross-checks above. See `analysis.py`.

## Recommendation (hypothesis, not a finding about user needs)
In this sample, human captions usually included some visible text, but on average only
about 3 of 5 did, and the number fell as image quality dropped. A product that reads
visible text aloud reliably, and prompts the user to retake very unclear photos, may
address a gap that is consistent with this data. Testing that would require data
about real users and the product, which this project does not have.

## Limitations
- Labels are one person's judgment and are subjective. Confidence intervals do not
  include this uncertainty.
- usable agreement with a second labeler was moderate (13 of 20), so the 8% unusable estimate is sensitive to labeler judgment.
- The sample is from the validation split only and uses unequal sampling rates, so
  val-wide results depend on weights.
- Bootstrap intervals ignore the finite-population correction (slightly wide), and the
  "given text" estimates use only 62 images.
- Small strata (False_0, False_1-2, True_3-5 for text) have too few images for firm
  conclusions.
- Keyword analysis is imprecise and was validated on only 20 captions per category.
- Captions were written by crowdworkers, not the photographers, and brand-name captions
  may reflect recognizing packaging rather than reading it.
- Image-quality and text flags may not be independent.
- Hazards were too rare to analyze.
- This analysis does not show what blind users need.
- text_visible depends on my readability threshold; 11 of 28 reviewed disagreements involved text I judged too small or partial to count.

## Reproducing
1. Create a virtual environment and install `requirements.txt`.
2. Download the annotation files and `val.zip` from the source above.
3. Run in order: `load.py` (creates `df.pkl`), `sample.py` (creates `sample_meta.csv`, `labeling_sheet.csv`,
   and extracts `sample_images/`), then label the images yourself, then `label.py`,
   `analysis.py`, `intervals.py`, and `charts.py`.
4. Labels are provided as `labels_public.csv` (image IDs and labels only, no notes and no captions).

## Attribution
Data: VizWiz-Captions, Danna Gurari, Yinan Zhao, Meng Zhang, and Nilavra Bhattacharya (2020),
obtained from https://vizwiz.org/tasks-and-datasets/image-captioning/. Licensed under
CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
Changes: I merged, filtered, sampled, labeled, and summarized the data.
The dataset creators do not endorse this analysis.

Citation (as given by the dataset page):
Captioning Images Taken by People Who Are Blind. Danna Gurari, Yinan Zhao, Meng Zhang, and Nilavra Bhattacharya. European Conference on Computer Vision (ECCV), 2020.
