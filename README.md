# Image Captions of Photos Taken by Visually Impaired People: A Data Analysis

## Purpose
This project analyzes human-written captions for images taken by people who are visually impaired,
to understand what captions typically mention and where they may fall short for an
audio-description use case.
It is an analysis project. No machine-learning model was trained or evaluated.

## Data
- **Dataset:** VizWiz-Captions, train and validation splits only. The test split
  has hidden captions and was not used.
- **Source and citation:** https://vizwiz.org/tasks-and-datasets/image-captioning/
- **License:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
- **Changes made:** Annotations were merged, filtered, and summarized.
  [TODO: add "a random sample was labeled by me" once that step is done]
- **Who wrote the captions:** Paid crowdworkers as per the dataset documentation,
  not the people who took the photos. Findings describe the captions, not what
  visually impaired users need.
- **Not included in this repo:** Annotation files and images are not republished.
  Download them from the source. Images may contain private information.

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
  These were excluded from content analysis.
- The two flags overlap but are different: 2,273 captions are both, 18,053 are
  precanned only, 1,859 are rejected only.
- Precanned captions were excluded from keyword analysis but used in the
  image-quality analysis.
- After excluding both flags, 133,720 captions remain, covering 30,408 images.
  The other 773 images have no clean captions and are excluded from keyword results.
- The 5 captions per image are not independent, so image-level claims are
  computed per image.

## Findings

### Caption length (all 155,905 captions)
- Mean:11.6 words 
- Median 10 words 
- Middle 50% between 9 and 13
- Minimum 6 words, Maximum 155 words (an outlier that appears to transcribe on-screen text)
Train and val are nearly identical. Captions on text-flagged images are about half a word longer on average
(11.8 vs. 11.3).

### Text in images
The dataset's image-level flag marks text as present when at least 3 of 5 workers
said so. By that flag, 62.7% of train images and 64.7% of val images contain text.
This is the dataset's crowdsourced flag.

### Image quality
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
flags may not be independent. I cannot tell which from this data alone.

### Keyword frequency in clean captions
Keyword lists are my own rough choices and are lower bounds or approximations,
not validated measures.

| Category | Share of captions | Share of images (with at least 1 match) |
|---|---|---|
| color | 41.4% | 79.8% |
| text | 8.9% | 26.3% |
| person | 7.7% | 19.2% |

Image-level shares are of the 30,408 images with at least one clean caption.

**Validation (20 random matched captions per category):**
- text: 17 of 20 genuine
- color: 19 of 20 genuine
- person: 16 of 20 genuine
  
**Text keywords undercount text mentions.** Among 79,316 clean captions on
text-flagged images with no text keyword, I read 20 at random. About 9 of 20
still included visible text from the item (for example a brand or product name).
With only 20 captions this estimate is rough. The 8.9% and 26.3% figures should be
read as lower bounds, and should not be compared directly with the 63-65% text flag.

### Hazards
Keyword matching did not give a valid hazard measure. Matches were frequently
non-hazards (car logos, "car wash", "stove-top" food). Hazard analysis relies
only on manual labeling of sampled images. [TODO: results]

## Manual Labeling

### Sampling design
- **Population:** the 7,750 validation images.
- **Strata:** dataset text flag (true/false) crossed with number of preset captions
  (0, 1-2, 3-5), giving 6 strata.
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

- Small strata are oversampled, so **overall estimates use weights**
  (stratum size / number sampled). Within-stratum results are unweighted but have
  only 33 images each, so margins are wide (roughly ±17 points near 50%).
- The text flag and preset count were hidden in the labeling sheet so they would
  not bias my judgment. They were joined back after labeling.
- Results describe the validation split only.

### Label definitions (fixed before labeling)
| Column | Values | Rule |
|---|---|---|
| `usable` | 2 / 1 / 0 |  2: I can tell what the main object is, including what it specifically is. 1: I can tell the general kind of object, but not what it specifically is. 0: I cannot tell what the main object is.|
| `text_visible` | 1 / 0 | Any readable text is visible to me in the image, including brand names, product names, numbers, and words on screens |
| `text_mentioned_n` | 0-5 | Number of the 5 captions that include actual text from the image (blank if `text_visible` = 0) |
| `hazard_present` | 1 / 0 | A real, physical hazard from the list below is in the scene |
| `hazard_mentioned_n` | 0-5 | Number of captions mentioning that hazard (blank if `hazard_present` = 0) |
| `notes` | text | Anything unusual, including privacy concerns |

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

### Reliability
[TODO: a second person independently labeled 50 randomly chosen images for `usable`,
`text_visible`, and `hazard_present`. Report percent agreement (and Cohen's kappa
if computed).]

### Results
[TODO: weighted estimates and per-stratum results, e.g. when text is visible, how
often captions include it. If fewer than about 10 hazard images were found, report
counts only, not percentages.]

## SQL Analysis
[TODO: describe the SQLite queries once written]

## Limitations
- Keyword matching is imprecise: false matches and missed synonyms.
- The text-mention figures are underestimates, as shown by the missed-text check.
- Validation checks used only 20 captions per category, so precision estimates are rough.
- Captions were written by crowdworkers, not by the photographers.
- Image-quality and text flags may not be independent.
- Manual labels are my own judgment and therefore subjective.
- This analysis does not show what blind users need.

## Reproducing
1. Create a virtual environment and install `requirements.txt`.
2. Download the annotation files from the source above into `annotations/`.
3. Run `load.py` (creates `df.pkl`), then `sample.py` (creates `sample_meta.csv`,
   `labeling_sheet.csv`, and extracts `sample_images/`).
4. [TODO: add analysis scripts]
