# 8. Glossary

## Words about the model

**Class.** A kind of thing a record can contain: Arm, Observation, Finding.
Written with a capital letter in this guide. Each piece of a record is of
one class or more.

**Property.** A named link or field. Some link one piece to another (an Arm
*has an Observation*); some hold a value (an Observation's *mean*). In the
technical files properties are written in camelCase: `hasObservation`,
`mean`, `sharedConcept`.

**Subclass.** A narrower kind of a class. An Outcome is a kind of Variable;
a dichotomous Observation is a kind of Observation. Anything true of a
Variable is true of an Outcome.

**Core model.** The structure shared by every field: the classes and
properties in this repository. Sometimes called the core.

**Vocabulary.** A field's or project's own terms and the fields it adds to
the core. See [Your vocabulary](6-your-vocabulary.md).

**Concept.** One term in a vocabulary's list, such as "Facility-based
delivery". A **concept scheme** is one such list; a **taxonomy** is a list
arranged as a hierarchy.

**Shared concept.** A concept in a vocabulary that many studies' own
measures or interventions are cases of. The link from a study's Variable to
it is how results are grouped across studies.

**Record.** One paper's data written in the model.

**Shape.** The one agreed way to write a kind of result, such as a
difference in differences. See [Kinds of result](4-kinds-of-result.md).

**Coder.** Whoever extracts data from a paper into a record: a person, or
a tool such as an extractor.

## Words about the technology

You do not need these to understand the model, but you will meet them in
the repository.

**Ontology.** A formal description of the kinds of thing in a domain and how
they relate. The core model is written as one, but used as a schema: a
statement of what the data looks like.

**OWL** (Web Ontology Language). The standard language the model is written
in. `ontology/evrepo-core.ttl` is the model in OWL.

**Turtle.** A text format for writing OWL and similar data. Files ending
`.ttl`.

**RDF.** The data model underneath OWL, JSON-LD and Turtle. It writes
everything as small statements of the form *this — has property — that*.

**JSON-LD.** JSON, a common data format, in which every field name stands
for a web address that defines it. Records are written in it. Files ending
`.jsonld`.

**IRI.** A web address used as a name. Each class and property in the model
has one, such as `https://vocab.evidence-repository.org/Observation`, so
that two records using it mean the same thing.

**SHACL.** A standard language for rules about data: "an Observation counts
no more units than its Arm". The model's rules are in
`shapes/evrepo-core-shapes.ttl`, and are also used to build data-entry forms.

**Validation.** Checking a record against the rules. A record that passes
is *valid*: well formed, though not necessarily correct.

**SKOS.** A standard for writing concept schemes and taxonomies. The core's
own short lists, such as the effect size metrics, are written in it.

**Namespace and prefix.** The shared start of a set of IRIs, and a short
name for it. The core's namespace is `https://vocab.evidence-repository.org/`,
and its prefix is `evrepo`, so `evrepo:Arm` means the Arm class.

## Words from evidence synthesis, as the model uses them

**Arm.** A group the study design created. Not a subgroup.

**Comparator.** The thing a comparison is made against: the control group,
the earlier time, a benchmark. It fixes the sign of an effect.

**Unit.** Whatever the study counts: a person, a pupil, a school, a
household. "Unit of analysis" says which.

**Study factor.** An Intervention or an Exposure: what sets an Arm apart.
