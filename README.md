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
- text: [TODO: your count] of 20 genuine
- color: [TODO: your count] of 20 genuine
- person: [TODO: your count] of 20 genuine after refinement
  (about 12 of 20 before removing "hand"/"finger" and possessive forms)

**Text keywords undercount text mentions.** Among 79,316 clean captions on
text-flagged images with no text keyword, I read 20 at random. About 9 of 20
still included visible text from the item (for example a brand or product name).
With only 20 captions this estimate is rough. The 8.9% and 26.3% figures should be
read as lower bounds, and should not be compared directly with the 63-65% text flag.

### Hazards
Keyword matching did not give a valid hazard measure. Matches were frequently
non-hazards (car logos, "car wash", "stove-top" food). Hazard analysis relies
only on manual labeling of sampled images. [TODO: results]

## Labeling Rules (defined before labeling)
- A hand is not a person mention unless the caption mainly describes the hand.
- Only loose pills count as hazards, not pill bottles.
- A keyword match counts only when the keyword is relevant to the category.

## Manual Labeling
[TODO: split used, sample size, sampling method and seed, columns labeled,
second-labeler agreement on about 50 items, results with margins of error]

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
3. Run `load.py` [TODO: add any further scripts].
