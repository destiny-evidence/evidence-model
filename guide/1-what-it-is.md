# 1. What the core model is

## The problem it solves

Every evidence project extracts data from studies: who was studied, what
was done, what was measured, what was found. Each project designs its own
extraction form, so the same trial ends up described in a dozen different
shapes. A tool built for one project's data cannot read another's, and
results cannot be pooled or compared across projects without someone
mapping one form onto the other by hand.

The core model is a shared answer to one question: **what is the structure
of a study's results, whatever the field?** A trial in education, a cohort
study in climate and health, and a survey of vaccine delivery all have
groups, measurements made on those groups at certain times, and comparisons
between those measurements. The core model names those parts and says how
they connect.

## Core and vocabularies

The model is split in two.

| | The core model | A vocabulary |
|---|---|---|
| Says | How a study's results are structured | What the things in a field are called |
| Example | "An Arm holds Observations; a Finding compares them" | "Reading fluency is an outcome in the literacy domain" |
| Owned by | Everyone who uses it, through this repository | A field, a review team or a project |
| Changes | Slowly, with review, in numbered versions | As often as the field needs |

The core never contains the content of a field. It has no list of outcomes,
interventions or populations. It has the *places* where a field's own
outcomes, interventions and populations go. A **vocabulary** fills those
places: its lists of terms (a *taxonomy*), and the fields it adds to the
core's parts. [Your vocabulary](6-your-vocabulary.md) explains how.

This split is what lets a tool learn the core once and then read any
record, whatever the field. A tool that understands Arms, Observations and
Findings can display, check and summarise a climate study and a literacy
trial alike, and show the field-specific detail without needing to
understand it.

## What a record is

A **record** is one paper's data written in the model. It is a set of linked
pieces: the study, its groups, the measurements on each group, and the
comparisons between them. Each piece points at the others it relates to,
rather than repeating them. A time point such as "baseline" is described
once, and every measurement taken at baseline points at it.

Records are written as JSON, a common data format, in a form called JSON-LD
that makes each field name a link to its definition. You will not usually
write records by hand: extraction tools and forms do that. You will see
fragments of them in this guide and in the [examples](https://github.com/destiny-evidence/evidence-model/tree/main/examples), and
they can be read without knowing the format.

## What the core model is not

- **Not a database or a form.** It describes the data. Forms, databases and
  viewers are built from it.
- **Not a list of terms for your field.** That is a vocabulary.
- **Not a reasoning system.** The model is written in OWL, a standard
  language for ontologies, but it is treated as a *schematic ontology*: its
  job is to give data a clear, shared structure, not to let a computer infer
  new facts.
- **Not a record of judgements about a study.** The core records what a paper
  reports. Appraisals made by a review, such as risk of bias, are a
  different kind of data and are not part of it.
- **Not finished.** See [What is still open](7-open-questions.md).

## Who uses it

Several tools in the DESTINY ecosystem read and write records in the core
model: an extractor that codes papers, a data viewer, the model map, and a
bridge that converts a Cochrane review's study data into the model and back.
A change to the core reaches all of them, which is why changes go through
review (see [How the model changes](9-changing-the-model.md)).
