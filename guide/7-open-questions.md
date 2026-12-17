# 7. What is still open

Version 2 has been tested against real papers and a Cochrane review's study
data, and those tests found the questions below. Each is a place where the
model cannot yet say something papers report, or where the right answer is
a judgement that needs people who know the evidence. They are the natural
agenda for review. The design notes in [docs/](https://github.com/destiny-evidence/evidence-model/tree/main/docs) give the detail.

## What a result can hold

- **Categories of one measure.** A paper reports ethnicity across five
  groups, or the share in each level of an ordered scale. Today each
  category is a separate Observation, with nothing to say they belong to one
  measure or should add up to the whole group. The same gap hides the boys
  behind a Characteristic called "Girls".
- **Numbers a model produced.** Adjusted means, Kaplan-Meier probabilities,
  survey-weighted percentages and rates per person-year are about one group
  but are not simple summaries of it. They have no home yet.
- **Counts of events that are not people.** 14 asthma attacks among 40
  children is not 14 out of 40.
- **"Not reported" or "not extracted".** An Observation with no numbers could
  mean either. A way to say the paper did not report it has been proposed
  but not settled.
- **More effect size metrics.** The core's list has no normalised gain or
  variance-explained measures.

## Kinds of comparison

- **Designs with no fixed shape**: more than two periods (staggered roll-out,
  event studies, interrupted time series), contrasts between groups of arms,
  interactions, dose-response, and mixed-methods integration. See [Kinds of result](4-kinds-of-result.md#results-that-have-no-shape-yet).
- **Which measure is the exposure** in an association between two measures.
- **What an estimate was adjusted for.** "Adjusted for age" should point at
  the Characteristic for age, and "adjusted for baseline" at the baseline
  Observation. Today an Adjustment has only a name, or a pointer to a whole
  Population.
- **The name "Finding".** It invites recording one for every result.
  "Comparison" would say what it is.

## Who, where and when

- **Exact criteria in coarse codes.** "Aged 10 to 13" coded as the band "9 to
  14" keeps only the band. The exact range survives only in the text.
- **Who an Intervention reached.** If only at-risk pupils in the treatment
  schools are taught differently, the record cannot say the Intervention
  reached part of the Arm.
- **Places within places.** A school in a district in a country is three
  unrelated Settings. Countries have no standard code in the core.
- **What a count counts** is free text, so "pupil" and "pupils" are different
  units to a computer.
- **Loss to follow-up.** Counts can be recorded at each level, but the stage
  each was taken at (randomised, started, analysed) is not, so attrition
  cannot be reliably worked out.

## Linking to vocabularies

- **How close a match is.** A link says a study's measure "is a case of" a
  shared concept. It cannot say the match is rough.
- **Who made the link.** A coder and a review may group the same measure
  differently; nothing records whose link is whose.
- **How far the links reach.** Today Variables, Interventions and Exposures
  link to shared concepts. Populations and Settings might too.
- **Better for whom.** Whether higher is better is stated per study, which
  fails where it differs between groups, and has no value for a measure
  where the middle is best, such as blood pressure.

## Before release

Some questions are about publishing rather than meaning: a published
context file so records can be read without the tools that wrote them, a
permanent address for each released version, a licence, and how version 1's
validation rules carry over.
