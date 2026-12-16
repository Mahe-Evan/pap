# Spotify Tracks Analysis — Responsibilities and Steps

## Research question

**Which audio features are associated with a track's popularity, and how do
genres differ in their audio profiles?**

Supporting questions:

1. Which audio features correlate most with popularity?
2. How do genres differ in their audio profiles?
3. Do explicit tracks differ from non-explicit tracks in popularity or
   features?
4. Optional: can audio features predict whether a track is popular
   (`popularity > 70`)?

The dataset has no release date, so it cannot answer questions about trends
over time. Associations and predictions do not show that audio features cause
popularity.

## Who owns what

Each task has one accountable owner. The reviewer's role is to check the
handoff, not to take over the task.

| Work item | Owner | Reviewer / partner |
|---|---|---|
| Shared setup and dataset access | Evan + Robin | Each other |
| Column definitions | Robin | Evan uses the agreed definitions |
| Profiling and cleaning | Evan | Robin checks assumptions and row counts |
| Basic exploration | Robin | Evan checks the table/row unit |
| Explicit vs. non-explicit | Robin, start to finish | Evan reviews the method |
| Popularity correlations | Evan calculates | Robin plots and interprets |
| Genre profiles and similarity | Evan calculates | Robin checks the handoff |
| Genre plots | Robin | Evan answers questions about the summary table |
| Optional prediction | Evan | Robin reviews the evaluation |
| Final results and presentation | Evan + Robin | Each presents their own findings |

## Dataset row units

Use the correct table for each question:

- **Track-level table (`tracks_unique`)**: one row per identified `track_id`.
  Use it for overall popularity correlations, explicit comparisons, and
  prediction. If popularity differs between a track's genre rows, the cleaner
  uses the median. Rows without a `track_id` are retained separately.
- **Track-genre table (`track_genre_rows`)**: one row per distinct
  (`track_id`, `track_genre`) pair. Use it for genre comparisons. A track can
  appear in multiple genres, so this table can have more rows than there are
  unique tracks.
- **Genre count**: the number of distinct `track_genre` labels, not the number
  of rows in the track-genre table.

In the current dataset run, there are **114 distinct genre labels** and
**113,550 track-genre rows**. Those rows are track-to-genre assignments, not
113,550 different genres. For example, one track listed under both rock and
jazz creates two track-genre rows. The current run also produces 89,741
track-level rows. These counts may change if the Kaggle dataset changes.

Keep the raw source unchanged. The cleaning code in `data_cleaning.py` builds
the two analysis tables; do profiling and interpretation in the notebook or
analysis sections, not inside the cleaner.

## Part 0 — Set up the shared work

**Accountable:** Evan and Robin together.

1. Confirm the shared GitHub repository and shared notebook. Use the project
   parts below as notebook section headings.
2. Agree on the Python environment and record required packages. The current
   script uses pandas; plots and optional modeling may need matplotlib,
   seaborn, and scikit-learn.
3. Agree where the raw dataset will live. Keep it unchanged, out of Git, and
   never store Kaggle credentials in the repository.
4. Load the data and confirm its shape, columns, and types. Record the Kaggle
   source and exact loading steps so both people can reproduce the load.
5. Add the research question, supporting questions, data source, and
   no-release-date limitation to the notebook introduction.

**Handoff / done when:** both people can load the same source, and the notebook
states the question and data limitations.

## Part 1 — Profile and clean the data

**Accountable:** Evan. **Reviewer:** Robin.

### 1A. Profile the raw dataset — Evan

1. Record the row and column counts, column names, data types, and a sample.
2. Count missing values by column and exact duplicate rows.
3. Inspect repeated `track_id` values. Check how many genres each repeated ID
   has and whether its non-genre metadata agrees.
4. Check popularity values, especially zero: record the count and proportion.
   Do not treat zero as missing automatically.
5. Review numerical ranges and investigate unusual values. Flag possible
   outliers for discussion; do not remove valid values just because they are
   statistically unusual.

### 1B. Confirm cleaning rules — Evan proposes; Robin reviews

1. Remove `Unnamed: 0` only if it is verified to be a sequential CSV row index.
2. Remove exact duplicate rows after excluding that index.
3. Preserve different genre assignments for the same track; do not globally
   deduplicate genre rows by `track_id`.
4. For one track-level row, use the median popularity across a track's
   distinct rows when popularity differs. If other non-genre metadata
   conflicts, stop and resolve it rather than selecting a row arbitrarily.
5. Keep rows with missing descriptive text if the values needed for analysis
   are present. Decide separately how to handle missing analysis features.
6. Keep popularity-zero tracks unless the analysis has a documented reason to
   exclude them; compare results with and without them if useful.

### 1C. Build and verify analysis tables — Evan

1. Run `clean_tracks` from `data_cleaning.py`.
2. Confirm that `tracks_unique` has one row per identified `track_id`.
3. Confirm that `track_genre_rows` has one row per distinct
   (`track_id`, `track_genre`) pair and retains multi-genre membership.
4. Record input and output row counts and the chosen conflict rules in the
   notebook. Keep the raw data unchanged.

**Handoff to Robin:** share both table names, their row counts, the row unit of
each table, missing-value decisions, and the popularity-median rule.

**Done when:** Robin confirms that the genre memberships are preserved and
that table counts match Evan's documented cleaning decisions.

## Part 2 — Basic exploration

**Accountable:** Robin. **Reviewer:** Evan.

1. Use `tracks_unique` for overall track counts and track-level summaries.
   Use `track_genre_rows` for counts and summaries by genre.
2. Produce `describe()` summaries for popularity and audio features. Include
   sample sizes and missing-value counts.
3. Count tracks by `explicit` and by `track_genre`.
4. Summarize popularity overall and by genre; show means and medians with
   counts.
5. List the ten most popular unique tracks with track name, artist, and
   popularity. If displaying a genre, make clear whether it is one or several
   genre assignments.
6. Write two or three observations supported by the displayed values.
   Distinguish the most common genres from the genres with the highest
   popularity.

**Handoff / done when:** Robin provides labeled tables, sample sizes, and
short written observations. Evan checks that each result uses the correct
table.

## Part 3 — Explicit vs. non-explicit

**Accountable:** Robin, from analysis through conclusion. **Reviewer:** Evan.

1. Use `tracks_unique`, and report explicit and non-explicit sample sizes.
2. Compare popularity with counts, means, medians, and distributions.
3. Compare selected audio features and show a readable plot.
4. Check whether popularity-zero tracks materially change the comparison.
   State the inclusion rule.
5. If using a statistical test, name it and explain its assumptions. Report
   effect size or group differences as well as significance.
6. Write a conclusion that answers the question and includes a limitation.

**Done when:** Robin's section contains the method, statistics, plot, and
conclusion. Evan reviews the method without taking over the analysis.

## Part 4 — Audio-feature correlations with popularity

**Calculation owner:** Evan. **Plot and interpretation owner:** Robin.

1. Evan agrees the feature list with Robin. Use appropriate numeric audio
   features; do not treat IDs or text as numeric. Treat `key`, `mode`, and
   `time_signature` as coded categories unless there is a specific reason to
   handle them otherwise.
2. Evan uses `tracks_unique` to calculate each selected feature's correlation
   with popularity and the feature-to-feature correlation matrix.
3. Evan reports sample sizes, missing-value handling, and whether
   popularity-zero handling changes key results.
4. Evan hands Robin a labeled matrix and the exact feature list.
5. Robin creates a readable heatmap, identifies the strongest positive and
   negative relationships, and describes their magnitude.
6. Together, state that correlation does not imply causation.

**Done when:** the calculation can be reproduced and Robin's heatmap and
interpretation match Evan's table.

## Part 5 — Genre profiles and similarity

**Accountable:** Evan. **Reviewer:** Robin.

1. Use `track_genre_rows`, preserving each track's distinct genre assignments.
2. Group by `track_genre`; calculate counts and mean audio features. Add
   medians or spread where they help explain within-genre variation.
3. Check group sizes and label the summary table's statistics and feature
   columns.
4. For similarity, standardize selected features before measuring distance.
   Document the features, standardization, and distance method. Do not present
   similarity as a quality ranking.
5. Hand Robin the summary table and the rows needed to plot distributions.

**Done when:** Robin can identify every feature and statistic and reproduce
the plots without guessing how Evan calculated the table.

## Part 6 — Genre plots

**Accountable:** Robin. **Data handoff:** Evan.

1. Confirm the genre summary has one row per genre and includes sample counts.
2. Create sorted, labeled bar charts for a manageable set of features.
3. Use `track_genre_rows` for boxplots or other distribution plots; a table of
   means cannot show within-genre variation.
4. Use separate plots or small multiples for features with different scales.
5. Write a brief interpretation that does not imply every track matches its
   genre average.

**Done when:** figures are readable, traceable to Evan's tables, and have
written interpretations.

## Part 7 — Optional popularity prediction

**Accountable:** Evan. **Reviewer:** Robin. Do this only after required work.

1. Define the positive class as `popularity > 70`; report its count and share.
2. Use `tracks_unique` and audio features only. Exclude popularity, names,
   IDs, and other target leakage.
3. Split training and test data before fitting preprocessing. Fit scaling or
   imputation on training data only, and fix the random seed.
4. Compare a simple model with a baseline. Report precision, recall, F1, and
   a confusion matrix; use ROC-AUC or PR-AUC if appropriate.
5. Explain limitations and do not claim the model proves causation.

**Done when:** the test-set evaluation is reproducible and clearly marked
optional. Skip it if time is short.

## Part 8 — Conclusions and presentation

**Accountable:** Evan and Robin together.

1. Evan writes conclusions for cleaning decisions, correlations, and genre
   profiles. Robin writes conclusions for basic exploration, explicit
   comparisons, and genre plots.
2. Together, answer the main research question using evidence from the
   notebook. Separate observations from speculation.
3. Check every claim against a table or figure and include sample sizes.
4. Restart and run the notebook from top to bottom. Fix stale outputs, hidden
   state, and broken paths.
5. Prepare slides with the question, data limitations, key results, and
   conclusions. Rehearse who presents each section.

**Done when:** the notebook runs cleanly, each result has a named owner, and
both people can explain the cleaning choices and row units.

## Suggested schedule

| Days | Evan | Robin |
|---|---|---|
| 1–2 | Complete shared setup; begin raw-data profile | Complete shared setup; document column meanings |
| 3–4 | Confirm cleaning rules; build and validate both tables | Review column meanings and cleaning handoff; complete basic exploration |
| 5–6 | Calculate correlations and genre profiles; hand off labeled tables | Complete explicit comparison; make correlation heatmap and interpretation |
| 7–8 | Finish required calculations; optional model only if time allows | Make genre plots and write interpretations |
| 9–10 | Check notebook and write Evan-owned conclusions | Prepare slides, rehearse, and write Robin-owned conclusions |
