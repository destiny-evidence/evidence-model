# 2. A study as a record

This page writes one study in the model, a step at a time. The study is a
small two-arm trial of a music therapy reading programme. Its record is in
[examples/two-arm-trial.jsonld](../examples/two-arm-trial.jsonld).

What the paper reports:

> 22 children received music therapy sessions; 20 continued with business as
> usual. At post-test, mean DIBELS Initial Sounds Fluency was 14.27 (SD
> 8.47) in the music therapy group and 11.90 (SD 6.42) in the control group.
> Mean difference 2.37 (95% CI −2.15 to 6.89).

## Step 1: the study

Everything hangs off an **Investigation**: the research reported in the
paper. A paper usually reports one; a paper reporting two separate studies
has two.

## Step 2: the groups

The trial has two groups, so the Investigation has two **Arms**: "Music
therapy" and "Control". An Arm is a group of units the design created, by
allocation (as here), by exposure, or by recruiting it separately.

The music therapy Arm has an **Intervention**, "Music therapy sessions". The
control Arm has none: business as usual is written as an Arm with no
Intervention and a description saying so.

## Step 3: what was measured, and when

The outcome is DIBELS Initial Sounds Fluency, written as an **Outcome**: the
particular measure this study used. It is described once, and both groups'
measurements point at it.

The time is "post-test", written as a **TimePoint**. It too is described
once and shared.

## Step 4: the measurements

Each Arm holds one **Observation**: a measurement of the outcome, on that
group, at post-test.

| Arm | Measures | At | n | Mean | SD |
|---|---|---|---|---|---|
| Music therapy | Initial Sounds Fluency | post-test | 22 | 14.27 | 8.469 |
| Control | Initial Sounds Fluency | post-test | 20 | 11.90 | 6.415 |

The outcome is a score each child has an amount of, so these are
**continuous** Observations, which hold a mean, SD and so on. An outcome each
child either has or has not (passed, vaccinated) would be **dichotomous**,
holding a count of events out of n.

## Step 5: the comparison

The paper compares the two groups, so the Investigation has a **Finding**. A
Finding is always a comparison: it *compares* the two Observations, and
names the control group's Observation as its **comparator**, the one the
other is compared against. Its **comparison type** is *between groups*.

Naming the comparator fixes the direction. The result reads "music therapy
minus control", so a positive difference favours music therapy on a measure
where higher is better. Without it, the sign of the effect would be a matter
of convention.

## Step 6: the number

The Finding has an **EffectEstimate**: the mean difference of 2.37, with its
standard error and confidence interval, and its **effect size metric**,
"mean difference". The estimate says which Observations it was derived from.

## The whole record

![Two Arms with one Observation each. A Finding compares the two, and its comparator is the control Arm's Observation.](../docs/img/shapes/2-between-groups.svg)

The figure shows this shape: two groups as rows, a measurement in each, and
a Finding to the right that compares them, its heavier arrow pointing at the
comparator. (The figure's labels and numbers are illustrative; the trial's
own are in the table above.)

In plain terms the record says:

```
Investigation
├── Arm "Music therapy"   ── Intervention "Music therapy sessions"
│     └── Observation: Initial Sounds Fluency, post-test, n 22, mean 14.27, SD 8.469
├── Arm "Control"         (business as usual, no Intervention)
│     └── Observation: Initial Sounds Fluency, post-test, n 20, mean 11.90, SD 6.415
└── Finding (between groups)
      compares both Observations; comparator: the control's
      └── EffectEstimate: mean difference 2.37 (95% CI −2.15 to 6.89)
```

## What else a record can say

The example is kept small. A fuller paper would let the record say more,
each in its own place:

- **Who was studied.** A **Population** on the Investigation, such as
  "kindergarten children", and one on each Arm for those allocated to it.
- **Where.** A **Setting**, such as "two public primary schools".
- **The baseline.** A second TimePoint, "pre-test", and an Observation of the
  same Outcome at pre-test in each Arm. The change in each Arm is then a
  Finding of its own (*change over time*), and the difference between the
  two changes a third (*difference in differences*). See [Kinds of result](4-kinds-of-result.md).
- **What the sample was like.** Mean age, share of girls: Observations of a
  **Characteristic**, not of the Outcome.
- **How many.** A count on the Investigation and on each Arm, beside the
  count on each Observation, with what is being counted (children, schools).
- **The unit and direction of the outcome.** That fluency is measured in
  "sounds per minute", and that a higher score is better.
- **A test.** If the paper reported "t(40) = 1.03, p = 0.31", a
  **HypothesisTest** on the EffectEstimate.
- **Where it came from.** Any part of the record can carry the passage of the
  paper it rests on (*supporting text*) and where that passage is (*source
  location*, such as "Table 2").

None of this changes the structure above. Each piece is added to the part it
describes.
