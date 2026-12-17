# 6. Your vocabulary

The core model says how results are structured. It says nothing about what
the things in your field are called. That is the job of a **vocabulary**:
the terms a field, a review team or a project uses to find, group and
compare studies.

A vocabulary has three parts.

1. **Lists of terms.** Delivery platforms, outcome domains, age bands,
   regions. Each list can be a hierarchy ("Campaign" with "Integrated
   campaign" under it). These are often called taxonomies, or *concept
   schemes*.
2. **Fields it adds to the core.** "Delivery platform" on an Intervention;
   "Age group" on a Population; "WHO region" on a Setting. Each field takes
   its values from one of the lists.
3. **Links from each study's own terms to the shared ones.** A study's
   "DIBELS Initial Sounds Fluency" is a case of the vocabulary's
   "phonological awareness".

## Where your fields attach

Each field you add says which part of the core it describes. These are the
parts vocabularies most often add to, with examples from two vocabularies
that have been mapped onto the model: one for HPV vaccine delivery and one
for climate and health (DESTINY). The [model map](map/index.html) shows both;
switch them on with the buttons at the top.

| Core part | Add fields that describe | Examples |
|---|---|---|
| Investigation | The study as a whole | Study design; data source; topic; publication type |
| Intervention | What was done | Delivery platform; delivery site; who delivered it; vaccine schedule |
| Exposure | What groups were exposed to | Extreme weather event; air pollution |
| Population | **Who could be in the group** | Age group; sex; school enrolment; vulnerable group |
| Setting | Where | Urban or rural; fragile or humanitarian context; WHO region; biome |

**A field on Population must decide membership.** Its values have to be
true of every member of the group: "female only", "in-school adolescents".
A dimension you want *figures about*, such as the share of girls or the
spread of household income, is a **Characteristic**, not a Population field.
The same idea can need both: sex as a criterion and sex as a measured share
answer different questions. See [Deciding where things go](5-where-things-go.md#population-or-characteristic).

**Give each facet its own field.** Age group, sex and school enrolment are
three questions with three answers. Put in one list, a coder can pick only
one of them.

In a record, a vocabulary's fields sit beside the core's on the part they
describe. Here a Population carries three fields from a vaccine delivery
vocabulary (the `vax:` ones), beside the core's name, description and
supporting text:

```json
"hasPopulation": {
  "@type": "Population",
  "name": "Pupils aged 9 to 14",
  "supportingText": "All enrolled pupils aged 9-14 years, both girls and boys, were eligible.",
  "vax:ageGroup":       { "@id": "vax:age-9-14" },
  "vax:sex":            { "@id": "vax:female-and-male" },
  "vax:schoolEnrolment":{ "@id": "vax:in-school" }
}
```

The core checks its own rules and lets your fields through. It cannot check
that your codes are right: that is for your vocabulary's own checks.

## Outcomes: linking a study's measure to your concept

Your vocabulary's outcomes are not core Outcomes. A core **Outcome** is one
study's measure, as that study used it. Your vocabulary's outcome is the
**shared concept** that many studies' measures are cases of.

Each study's Variable links to your concept with a **shared concept** link.
That link is where results are joined across studies: ask for every
Observation whose Variable links to "phonological awareness", and you get
every study's measure of it, whatever test each used.

The same link works for Interventions and Exposures: each study's own
programme links to your vocabulary's concept for that kind of programme.

```json
{ "@type": "Outcome", "name": "Started oral prednisolone",
  "sharedConcept": { "@id": "review:outcome-treatment-failure" } }
```

A study's measure can link to concepts in more than one vocabulary. A
vocabulary can also define its own, more specific kind of link (for
example, "measures the construct" as distinct from "uses the instrument"),
declared as a narrower version of the shared concept link, so that tools
which only know the core link still find it.

## Designing a vocabulary for the core

A practical order of work for a field joining the model:

1. **List what your users need to search and group by.** "Studies of
   school-based delivery in fragile settings" tells you that you need a
   delivery site on Intervention and a fragility context on Setting.
2. **For each, find the core part it describes.** If you cannot tell whether
   it is about the study, the groups, who was in them, where they were, or
   what was measured, that is worth settling first.
3. **For anything about people, apply the membership test.** Criterion:
   Population field. Measured: Characteristic.
4. **Keep outcomes and interventions as concepts to link to,** not as fields
   with a fixed list on the core's Outcome.
5. **Try it on real papers.** The questions a coder cannot answer are the
   ones the vocabulary has not settled.

The [model map](map/index.html) lets you sketch this: press **+** on a box to
add a field of your own, give it a list of options, and see where it sits.
What you add is kept in your own browser and is not sent anywhere.
