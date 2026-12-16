# Evidence Appendix — NexaBank Complaint Intelligence

## A. Source record

**Dataset:** Consumer Complaints (Kaggle dataset uploaded by Sebastien Verpile)  
**Kaggle URL:** https://www.kaggle.com/datasets/sebastienverpile/consumercomplaintsdata  
**Original source identified on Kaggle:** Consumer Financial Protection Bureau (CFPB)  
**Licence shown on Kaggle page:** CC0: Public Domain  
**Actual download date:** [STUDENT: enter the date you downloaded the CSV]  
**File analysed:** `Consumer_Complaints.csv`  
**Rows:** 903,983  
**Original columns:** 18  
**Date received coverage:** 1 December 2011 to 15 November 2017  
**Identifier check:** 903,983 unique Complaint IDs; zero duplicates.

The source is external evidence about complaints made to financial-services firms. It is not a NexaBank dataset. NexaBank is fictional.

## B. Preparation and filters

1. Read the entire CSV; no rows were removed from the main analysis.
2. Parsed `Date received` to a date field for period checks and time grouping.
3. Treated the literal source value `N/A` in `Consumer disputed?` as missing (pandas default NA parsing). An independent standard-library CSV recount preserved `N/A` as a literal category and reconciled the same 135,408 missing statuses.
4. Used the full file for total counts and `Timely response?`.
5. Defined the complete dispute cohort as `Date received < 2017-04-01`. This gives 755,104 rows, all with a known dispute status. April 2017 has 13,471 known and 5,053 missing dispute values; May 2017 onward has no known dispute values in this file.
6. Defined a banking-related subset using the exact Product labels: `Bank account or service`, `Checking or savings account`, `Money transfers`, `Credit card`, `Credit card or prepaid card`, `Prepaid card`. This yields 206,438 full-file records and 181,835 complete-cohort records. This is a product-based subset, not a digital-only bank sample.

## C. Data dictionary

See `evidence/data_dictionary.csv` for the working definitions and use/caution for key fields. Key distinctions:
- `Timely response?`: response-process indicator.
- `Company response to consumer`: recorded response category.
- `Consumer disputed?`: historical feedback indicator; not a direct satisfaction measure or confirmed resolution date.
- `Date sent to company`: CFPB forwarding date; not the date the complaint was resolved.
- `Consumer complaint narrative`: consumer account where provided; do not treat as verified fact or publish the full narrative.

## D. Insight register (six findings)

| ID | Question and finding | Filter | Evidence label | Decision implication |
|---|---|---|---|---|
| I1 | 879,376/903,983 (97.28%) marked timely; 24,607 not timely. | Full file | Observed | Keep timeliness as process measure, not sole outcome measure. |
| I2 | Dispute rate: timely 144,962/733,777 (19.76%); not timely 2,569/21,327 (12.05%). | Received before 1 Apr 2017; known dispute status | Observed association | Do not assume faster response means fewer disputes; no causal claim. |
| I3 | “Closed without relief”: 4,811/17,868 (26.93%) disputed; “Closed with monetary relief”: 5,426/50,613 (10.72%). | Complete cohort; response category | Observed association | Review response substance and customer feedback, not closure label alone. |
| I4 | Six selected banking/card/transfer product labels: 206,438/903,983 (22.84%) of full file; 181,835 in complete cohort. | Exact Product labels | Observed | Use subset as a focused lens, while acknowledging it is not digital-bank-only. |
| I5 | Dispute field complete through March 2017; April partial; May 2017 onward entirely missing. | Monthly missingness by Date received | Observed data-quality finding | Use fixed complete cohort; do not compare incomplete 2017 annual rate. |
| I6 | Full known-status dispute rate: 148,378/768,575 (19.31%); complete-cohort rate: 147,531/755,104 (19.54%). The full known denominator includes 13,471 partial-April records. | Full known statuses versus complete cohort | Observed | State the denominator and time period with every rate. |

**Product subset detail in the complete cohort:** Bank account or service 84,971 (15,985 disputed; 18.81%); Credit card 87,865 (18,141; 20.65%); Money transfers 5,263 (776; 14.74%); Prepaid card 3,736 (534; 14.29%). Two of the six selected labels do not appear in the complete cohort because the dataset's product taxonomy changed over time.

## E. Claims tested

### E. Claims tested

**1. Regulator claim**

Claim: The CFPB's Consumer Complaint Database webpage states that 99% of complaints sent to companies receive timely responses.

Source: Consumer Financial Protection Bureau, Consumer Complaint Database (official webpage): https://www.consumerfinance.gov/data-research/consumer-complaints/

Verdict: **Can't tell.**

The historical CSV covers complaints received between December 2011 and November 2017, while the current CFPB webpage does not specify a directly comparable historical period and population for its 99% headline. The historical extract records 97.28% of complaints as timely. These figures cannot be treated as a direct contradiction because their periods and potentially their denominators differ.

**2. AI-generated claim**

Claim: "Timely responses necessarily correspond to fewer consumer disputes."

Source: AI-generated analytical suggestion, checked against the complete dispute cohort in the Consumer Complaints dataset.

Verdict: **Does not hold in this cohort.**

The recorded dispute rate was 19.76% for timely responses (144,962 of 733,777) and 12.05% for not-timely responses (2,569 of 21,327). This descriptive comparison does not establish causation and does not imply that slower responses are preferable.

**3. AI-generated claim**

Claim: "Complaints recorded as closed with monetary relief have a lower dispute rate than those recorded as closed without relief."

Source: AI-generated analytical suggestion, checked against the complete dispute cohort and recorded company response categories.

Verdict: **Holds descriptively.**

The recorded dispute rate was 10.72% for complaints closed with monetary relief (5,426 of 50,613), compared with 26.93% for complaints closed without relief (4,811 of 17,868). This association does not establish that monetary relief caused the lower dispute rate or that customers confirmed satisfaction.

**Overall interpretation:** The three tests show why response timeliness, recorded response categories and customer feedback should be considered together. None of these historical associations independently measures confirmed customer satisfaction or proves causation.

## F. Numerical checks

1. Timely Yes + No = 879,376 + 24,607 = 903,983.
2. Dispute Yes + No + missing = 148,378 + 620,197 + 135,408 = 903,983.
3. Complaint IDs: 903,983 unique; zero duplicates.
4. Complete cohort: 755,104 rows; zero missing dispute statuses.
5. Banking product filter: exact-label count = 206,438 full file and 181,835 complete cohort.
6. Response-category denominators sum to the complete cohort.
7. **Independent check:** `evidence/independent_recount.txt` uses Python's standard-library `csv.DictReader`, separately from the pandas analysis, to recount all rows, timeliness, dispute status and unique complaint IDs.

## G. Test log

Complete `evidence/test_log_template.csv` after opening the live GitHub Pages build on another browser/device. Required tests include:
- Full-file count.
- Hidden figure recalculated against raw CSV.
- Privacy check.
- Voice-route check.
- A question the data cannot answer.
- Data coverage check.

Do not mark a test as passed until you have personally run it against the published page. Record corrections and retests.

## H. Privacy note

The public dashboard reads `summary.json`, not raw complaint rows or narratives. No individual-level record is displayed. The concern route is a demonstration only: it stores user-entered text in local browser storage, transmits nothing, and has a clear-trace control. It warns users not to enter personal, financial or sensitive information. This is not a real NexaBank service channel. For the public GitHub repository, do not include student numbers, personal details, private API keys or unredacted complaint narratives.

## I. AI-use log

AI assisted with code drafting, data analysis planning, dashboard construction and document drafting. The student must keep evidence of consequential AI sessions in `ai-log/`, state what AI did, independently check the output, and record whether it was accepted, corrected or qualified. The original hunch was written on 9 December before AI use and should remain unchanged. **The Struggle entries, human traces and closing audit must be written/created by the student without AI.**
