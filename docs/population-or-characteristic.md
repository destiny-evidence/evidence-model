# Proposal: Population or Characteristic

Status: proposed, on branch `claude/project-thread-r8tyv6`. Builds on
[shared-concept.md](shared-concept.md). Documentation and comments only: no
term is added or removed.

## The problem

There are two places to describe who was studied, and nothing said which to
use.

- A domain vocabulary codes a `Population`. The HPV vaccine delivery
  vocabulary codes each one by age group, sex, school enrolment and special
  population: "9 to 14 years", "female only", "in-school adolescents".
- A paper's baseline table reports figures about the participants: mean age
  11.3, 38% with a mother who finished secondary school. Those are
  Observations of a `Characteristic` ([characteristics.md](characteristics.md)).

Age appears in both. Without a rule, one coder puts "girls aged 9 to 14" on
the Population and another records it as a Characteristic, and a reader
looking for studies of adolescent girls has to search both and still cannot
tell a criterion from a measurement.

## The rule

**A Population says who is in the group. An Observation of a Characteristic
says what the members were like, as measured.**

To choose, ask: *could a unit without this property still have been in the
group?*

- **No: it decides membership.** It goes on the `Population`, coded by the
  vocabulary. Inclusion criteria, the sampling frame, and what splits a
  subgroup off all decide membership.
- **Yes: it describes members who are already in.** It is an Observation of
  a `Characteristic`, on the Arm or Population it describes, with its count,
  statistic and time point.

| What the paper says | Decides membership? | Where it goes |
|---------------------|---------------------|---------------|
| Girls aged 9 to 14 enrolled in school were eligible | Yes | `Population`, coded age group 9 to 14, female only, in-school |
| Mean age 11.3 (SD 1.1) | No | Observation of the Characteristic "Age" |
| 38% of mothers had completed secondary school | No | Observation of a Characteristic |
| 412 participants, all girls | Yes | `Population` coded female only; 412 is the `n` |
| Boys and girls were both eligible; 52% were girls | Both | `Population` coded female and male; the 52% is an Observation of a Characteristic |
| Results given separately for girls and boys within one Arm | Yes, for each subgroup | Two Populations, each `subPopulationOf` the Arm's, coded female only and male only |

`examples/population-or-characteristic.jsonld` writes a mixed-sex version of
these rows as one record: the criteria coded on the study's Population, mean
age and the share of girls as Characteristics, and girls and boys in one Arm
as two Populations.

## Why the line is not "codes on the Population, numbers on the Characteristic"

It is tempting to say that broad, coded concepts go on the Population and
numeric descriptions go on a Characteristic. That is the right outcome for
most cases, but the wrong test.

- "Aged 9 to 14" is a numeric range, and it decides membership. It belongs on
  the Population.
- "52% girls" is about a category, and it is measured. It belongs on a
  Characteristic.

A test on the form of the value puts both of these in the wrong place. What
matters is whether the value says who could be in the group or what the
members turned out to be. A vocabulary codes a Population with broad
concepts because it is used to find and group studies, not because
membership is never numeric.

## What follows from it

**A Population code holds for every member.** "Female only" is true of each
girl. "Female and male" is true of each member too: it says the group was
open to both. A share, such as 52% girls, is never a Population code.

**A figure does not decide membership.** A mean age of 11.3 does not make
every member 9 to 14. Where a paper gives only figures, any age group coded on
the Population is the coder's judgement, not something reported. Record the
text it rests on in `supportingText`, or leave the code out. Do not code a
band from a mean and leave the reader to think it was a criterion.

**Membership is fixed when the group is formed; Characteristics can change.**
A Population has no time point. Anything that can change during the study,
such as age at follow-up or being in school at endline, is an Observation at
a `TimePoint`. If it changed what defines the group, that is a different
Population, linked with `subPopulationOf`, as an analysed subset is.

**What splits a subgroup is membership.** Girls and boys reported separately
within one Arm are two Populations, each coded by sex. No Characteristic is
needed to say so. One is needed only if figures are reported about it, such
as the share of girls in each Arm.

**Both may be stated, and they are not checked against each other.** A
Population coded "female only" and an Observation of 89% girls disagree.
The shapes cannot catch it, because the codes belong to the vocabulary, not
the core. A reader asking "which studies were of girls only?" reads the
Population; a reader asking "what share were girls?" reads the Observations.

## For vocabularies

- **Attach a coded property to `Population` only if its values decide who is
  in a group.** The HPV target population scheme fits: age group, sex, school
  enrolment and special population are all criteria. Each is a facet of its
  own, so each is better as its own property than as a branch of one scheme.
- **A dimension you want figures about is a `Characteristic`.** Its concept
  belongs in the vocabulary, and each study's Variable points at it with
  `sharedConcept`. The HPV equity dimensions (age, ethnicity, socioeconomic
  status and so on) are dimensions of this kind.
- **The same idea can need both.** Sex as a criterion ("female only") and sex
  as a measured share ("52% girls") answer different questions. Keep them as
  a Population property and a Characteristic concept, rather than one
  property used for both.

## Still open

- **An exact criterion is lost in a coarse code.** "Aged 10 to 13" coded as
  "9 to 14 years" keeps only the band. The exact range lives only in the
  Population's `description`. The core has no structured way to state a
  numeric criterion, and this proposal does not add one.
- **A Population code inferred from figures is not marked as inferred.**
  `supportingText` shows what it rests on, but nothing says "the paper did not
  state this criterion". A vocabulary that cares can wrap the code in a
  `CodingAnnotation`; the core does not require it.
- **Who the units are, and who they are not, overlap with Setting.** "In
  school" describes the pupils; "a school" is where. A vocabulary can code
  "out-of-school adolescents" on the Population and "hard to reach" on the
  Setting, and the line between them is the one in
  [population.md](population.md): a Setting is where, a Population is who.
