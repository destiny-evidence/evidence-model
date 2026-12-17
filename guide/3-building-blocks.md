# 3. The building blocks

Each part of the model is a **class**: a kind of thing a record contains.
This page takes them in the order a record is usually built. The [model map](map/index.html) shows the same parts and how they connect.

## The study and its groups

### Investigation

The research reported in a paper. Everything else in a record belongs to an
Investigation. It holds the study's Arms, its Findings, and any result
about the study as a whole.

*Records are attached to a paper in the repository by a wrapper called a
LinkedDataEnhancement, which holds one or more Investigations. You can
ignore it: it is plumbing.*

### Arm

A group of units that the design created: a treatment group, a control
group, the exposed and the unexposed, or a group recruited separately. The
units may be people, schools, villages, anything. An Arm is described once
and holds the Observations made on it.

**Often confused with:** a subgroup. Girls and boys within a treatment group
were not allocated separately and received the same thing. They are two
Populations within one Arm, not two Arms. See [Deciding where things go](5-where-things-go.md#arm-or-subgroup).

A study with a single group still has one Arm.

### Intervention and Exposure

What sets an Arm apart, and what the study asks the effect of: the I in
PICO, or the E in PECO. Together they are called **study factors**.

| | Means | Example |
|---|---|---|
| **Intervention** | Something someone applied | A tutoring programme; a sugar tax; a vaccine delivered at school |
| **Exposure** | Something nobody applied | A flood; a heatwave in an exam year; living near a motorway |

A control group usually has neither. A programme given only to flooded
households has one of each.

### Population

Who or what was studied: the kind of units, and what decides membership.
"Girls aged 9 to 14 enrolled in school." A Population can be stated for the
whole study, for an Arm, and for an Observation that rests on fewer or
different units than its Arm (a subgroup, or the subset that was analysed).
A smaller Population says it is part of a larger one.

Your vocabulary codes a Population with its own terms, such as an age band.

### Setting

Where: a country, a region, a kind of place, an institution. "Rural primary
schools, Kenya." Stated for the study, and for an Arm or Observation only
when it differs. In a cluster trial the clusters are Settings.

**Often confused with:** Population. A Setting is where; a Population is
who. "Pupils" is a Population; "schools" are usually the Setting. When the
schools themselves are what is measured, they are the Population.

## What was measured

### TimePoint

When a measurement was made, relative to the study: baseline, week 8,
six-month follow-up, before the policy. Each time is described once and
shared by every Observation made then, in every Arm. A TimePoint can say
which earlier time it follows.

### Variable: Outcome and Characteristic

A **Variable** is the specific thing a study measured, *as that study
measured it*: a particular test, scale, count or question. Two studies that
used different reading tests have two different Variables, even though both
are "reading". What joins them is a link to a shared concept in a vocabulary
(see [Your vocabulary](6-your-vocabulary.md)).

There are two kinds:

| | Means | Example |
|---|---|---|
| **Outcome** | What the study set out to measure | Reading score; vaccine uptake |
| **Characteristic** | What describes who was studied | Age; sex; prior attainment |

A plain Variable, neither, is for anything else measured on each unit, such
as an exposure measured per person in an association study.

A Variable can say its unit ("letters per minute", "mmHg") and which
direction is better (*higher is better*, *lower is better*, or *neither*).

### Observation

A single measurement: one Variable, on one group, at one time. It holds the
numbers the paper reports for that group.

| Kind | For | Holds |
|---|---|---|
| **Dichotomous** | A measure each unit has or has not | Events, n, percentage |
| **Continuous** | A quantity each unit has an amount of | n, mean, SD, SE, median, quartiles, range |
| Plain Observation | The kind cannot be told, or is neither | n |

Any of them can hold a confidence interval. An Observation with no numbers
at all is allowed and useful: it says that a group was measured on
something at a time, even when the paper gives only the comparison.

An Observation belongs to an Arm, or to the Investigation when it is about
the study as a whole: a figure pooled across the Arms, the "all
participants" column of a baseline table, or a result about no group at all
(an agreement signed with a ministry).

A qualitative observation is an Observation too, with its content in the
description.

## What was found

### Finding

**A comparison.** A Finding compares two or more Observations, and usually
names one of them as the **comparator**, the one compared against (the
control, the earlier time). Its **comparison type** says what kind of
comparison it is: between groups, change over time, difference in
differences, or association.

**Often confused with:** any result. "Prevalence was 12%" is a finding in
everyday speech but not a Finding here: it is an Observation on its own. To
list everything a study found, read its Observations as well as its
Findings.

A Finding can carry a description of what it found in the coder's words,
which is how a result reported only in prose ("significantly higher among
women") is recorded.

### EffectEstimate

The number a comparison produced: a risk ratio of 0.8, a mean difference of
2.4, with its standard error and confidence interval. It says which **effect
size metric** it is (odds ratio, Hedges' g and so on), how it was obtained
(extracted from the paper or computed from the Observations), and which
Observations it was derived from. A Finding may have several.

### Adjustment

Something an estimate was adjusted for: age, baseline score, differences between the groups.

### HypothesisTest

A reported statistical test: its statistic, degrees of freedom and p-value.
Which test it was (a paired t-test, a chi-squared test) is recorded as its
kind, so a reader knows a statistic of 8.4 is an F and not a t. It hangs off
the estimate it tests, or off the Finding when the paper gives a test and no
estimate.

### Benchmark

A fixed value an Observation is compared with that the study did not
measure: a national rate, a pass mark, zero. It says what the value is and
where it came from. A comparison group that was actually measured is an Arm,
not a Benchmark.

## Things every part can carry

| Field | Holds |
|---|---|
| name | A short label |
| description | A description in the coder's own words |
| supporting text | The passage of the paper it rests on, verbatim |
| source location | Where that passage is: "Table 2", "p. 14" |

Keeping the coder's words and the paper's words in separate fields means a
reader can always tell which is which. A description with no supporting
text is visibly unsupported.

**Counts** (`n`) can be stated on the Investigation, on an Arm and on an
Observation, each as the paper reports it, with a **unit of analysis** saying
what is counted: pupils, schools, households.

**Coded values with provenance.** A field a vocabulary codes can be wrapped
so that it records the value, the text it was coded from, and a status:
*coded*, *not applicable*, or *not reported*. This is how "the paper does not
say" is told apart from "nobody has coded this yet".

## Lists the core keeps

The core has a few short lists of its own, because every field needs them:

- **Comparison types:** between groups, change over time, difference in
  differences, association.
- **Effect size metrics:** mean difference, Hedges' g, Cohen's d, Glass's
  delta, odds ratio, risk ratio, risk difference, correlation.
- **Estimate sources:** extracted from the paper, computed from summary
  statistics, converted from another metric, provided by the authors.
- **Desirable direction:** higher is better, lower is better, neither.

Everything else that is a list of terms belongs in a vocabulary.
