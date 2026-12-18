# 5. Deciding where things go

Most disagreements between coders come down to a handful of choices. Each
has a rule, and a question to ask. The rules come from mapping real papers,
and the reasoning behind each is in the design notes linked at the end of
its section.

## Observation or Finding

**Ask: is something being compared?**

- No: it is an **Observation** on its own. Prevalence, a mean score, a
  qualitative theme.
- Yes: the things compared are Observations, and the comparison is a
  **Finding**.

A Finding is never used for a single result, however important. See
[observation-model.md](../docs/observation-model.md).

## Population or Characteristic

Both describe who was studied. **A Population says who is in the group. An
Observation of a Characteristic says what the members were like, as
measured.**

**Ask: could a unit without this property still have been in the group?**

- **No, it decides membership.** It goes on the **Population**, coded with
  your vocabulary's terms. Inclusion criteria, the sampling frame, and what
  splits off a subgroup all decide membership.
- **Yes, it describes members who are already in.** It is an Observation of
  a **Characteristic**, with its count, statistic and time point.

| What the paper says | Where it goes |
|---|---|
| Girls aged 9 to 14 enrolled in school were eligible | Population: aged 9 to 14, female only, in school |
| Mean age 11.3 (SD 1.1) | Observation of the Characteristic "Age" |
| 38% of mothers had completed secondary school | Observation of a Characteristic |
| Boys and girls were eligible; 52% were girls | Population: female and male. The 52% is an Observation of a Characteristic |
| Results given separately for girls and boys in one Arm | Two Populations within the Arm, one female only, one male only |

The test is not whether the value is a number. "Aged 9 to 14" is numeric
and decides membership. "52% girls" is about a category and was measured.

Membership is fixed when the group is formed, so a Population has no time.
Anything that can change during the study, such as age at follow-up, is an
Observation at a TimePoint. See
[population-or-characteristic.md](../docs/population-or-characteristic.md).

## Population or Setting

**A Setting is where. A Population is who.**

"In-school adolescents" describes the people; "a school" is a place. Whether
schools are a Setting or a Population depends on what was measured: for
pupils' test scores the schools are the Setting; for a school-level outcome
the schools are the Population and the district is the Setting. See
[population.md](../docs/population.md) and [setting.md](../docs/setting.md).

## Arm or subgroup

**An Arm is a group the design created**: by allocation, by exposure, or by
recruiting it separately. **A subgroup is a split of an Arm by what its
members are like.**

**Ask: was anything done differently to them, or were they recruited
separately?**

- Yes: separate **Arms**.
- No: one Arm, and each subgroup is a **Population** on the Observations
  that report it.

A survey that compares women with men has one Arm and two subgroups. See
[population.md](../docs/population.md).

## Arm or the whole study

An Observation belongs to an Arm when it is a measurement on that group. It
belongs to the **Investigation** when it is about the study as a whole:

- figures pooled across all the Arms, or across some of them;
- the "all participants" column of a baseline table;
- a result about no group of units, such as a policy adopted.

A study with one group keeps that group as an Arm, and its results normally
belong to it. Never invent an Arm, such as "all arms pooled", to hold a
whole-study result. See
[study-level-observations.md](../docs/study-level-observations.md).

## Intervention or Exposure

**Ask: did someone apply it?**

- Yes: **Intervention**, even if the paper calls it an exposure.
- No: **Exposure**. A flood, a heatwave, job loss.

An exposure that sets a group apart (flooded households against unflooded
ones) is an Exposure on that Arm. An exposure measured on each unit (each
person's air pollution level, correlated with lung function) is a
**Variable** that Observations measure, in an association. A study can have
both. See [study-factors.md](../docs/study-factors.md).

## Outcome or Characteristic

**Ask: why did the authors measure it?**

- To answer their question: **Outcome**.
- To describe the sample: **Characteristic**.
- Neither, such as a predictor: a plain **Variable**.

**A baseline score is not a Characteristic.** A reading score measured
before the programme is an Observation of the Outcome at the baseline
TimePoint, which is what lets a change over time be written. Where a number
is printed in the paper (Table 1 or Table 3) says nothing about which it is.
See [characteristics.md](../docs/characteristics.md).

## The study's measure or the shared concept

**A Variable is the measure as this study used it.** "DIBELS Initial Sounds
Fluency" and "a teacher-made phonics test" are two Variables, in two
records. Neither is "phonological awareness". That concept lives in a
vocabulary, and each study's Variable *links* to it. The same goes for an
Intervention or an Exposure: each study's own programme links to the
vocabulary's concept for that kind of programme.

So: name the Variable as the paper does, and let the link do the grouping.
See [Your vocabulary](6-your-vocabulary.md).

## Dichotomous or continuous

**Ask: does each unit have it or not, or have an amount of it?**

- Has it or not (vaccinated, passed, abstinent): **dichotomous**.
- An amount of it (score, weight, days in hospital): **continuous**.

The kind follows the measure, not what was printed. If smoking abstinence is
reported as a count in one group and not reported at all in another, both
Observations are still dichotomous.

## What is not an Observation's number

**Ask: could you get this number by counting or summarising the group's own
units, with no statistical model?**

If not, it does not go on an Observation. These fail the test and have no
home yet:

- a Kaplan-Meier probability of survival by a given time;
- a weighted percentage from a survey;
- an adjusted or least-squares mean;
- a rate per person-year.

See [observation-kinds.md](../docs/observation-kinds.md).

## Numbers never come from prose

If the paper says "significantly higher in the treatment group" and gives
no figures, the record says that in words: the Finding's description, with
the sentence as supporting text. A result called "significant" gets no
p-value, even where the paper states its alpha. A number is recorded only
where the paper gives it.

## Where it rests

Every coded choice is the coder's judgement, even when the paper states the
answer outright. Put the passage it rests on in supporting text. A
Population coded "9 to 14 years" from "pupils aged 9 to 14 were eligible"
and one coded from "mean age 11.3" then read differently, and a reader can
tell which is which.
