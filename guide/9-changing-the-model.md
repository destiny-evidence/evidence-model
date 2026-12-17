# 9. How the model changes

Many tools and many records depend on the core model, so it changes slowly
and every change is reviewed. Vocabularies can change as fast as their
field needs; the core cannot.

## Versions

The model is released in numbered versions, and every tool and record says
which version it uses.

- **Within a version, nothing is taken away or redefined.** A version can
  add a class or property, or let an existing one apply more widely. A
  record that was valid stays valid.
- **A new major version may remove things,** on the record. Each removed
  term is listed with what replaces it, and the earlier version stays
  published, so records written for it keep their meaning.
- **A name never changes meaning.** Once a term has been removed, its name
  is never used again for something else. If a meaning has to change, the
  term gets a new name.

Version 2 is such a break from version 1: it is built around Observations
rather than Findings, and a script converts version 1 records.

## What a change needs

Every change to the core comes with:

1. **A reason, from real data.** The design notes in [docs/](https://github.com/destiny-evidence/evidence-model/tree/main/docs) each
   start with the problem a paper, a review or a vocabulary ran into.
2. **A worked example.** A record in [examples/](https://github.com/destiny-evidence/evidence-model/tree/main/examples) that uses the
   change, which the automatic checks then run against.
3. **A plain definition** for every new term.
4. **A note in the [changelog](../CHANGELOG.md)**, and, for a breaking change,
   how to convert existing records.

The checks run on every change: each example must pass the model's rules,
deliberate mistakes must be rejected, and no removed term may come back.

## How to take part

You do not need to write the technical files to shape the model. The most
useful contributions from people who know the evidence are:

- **A paper that does not fit.** A result you cannot see how to write, or
  that two of you would write differently. Real cases drive every design
  decision here.
- **A judgement on a rule.** Each rule in [Deciding where things go](5-where-things-go.md) is a judgement about how evidence is reported.
  Say where it breaks.
- **An answer to an open question.** See [What is still open](7-open-questions.md).
- **Your field's vocabulary,** mapped onto the core, and the questions it
  raises.

Changes are discussed and reviewed on GitHub, the site that hosts this
repository: as an *issue* for a problem or question, or a *pull request*
for a proposed change to the files. A pull request shows every changed
line and gathers the discussion beside it.

## The rest of the repository

| Where | What it is |
|---|---|
| [docs/](https://github.com/destiny-evidence/evidence-model/tree/main/docs) | Design notes: one per decision, with the problem, the design, what it was tested on and what is left open. Written for maintainers. |
| [examples/](https://github.com/destiny-evidence/evidence-model/tree/main/examples) | Worked records, most from real papers, checked on every change. |
| `ontology/evrepo-core.ttl` | The model itself, in OWL. |
| `shapes/evrepo-core-shapes.ttl` | The rules records are checked against, also used to build forms. |
| `migration/` | Converts version 1 records to version 2. |
| `tests/` | The automatic checks. |

## Previewing the website

The guide, the model map and the design notes are published as a website
with GitHub Pages. To see the site on your own computer before a change is
merged, you need Ruby 3 and Bundler (on a Mac, `brew install ruby`; the Ruby
that comes with macOS is too old). Then, from the top of the repository:

```bash
.github/pages/serve.sh
```

The first run installs what it needs, which takes a few minutes. Then open
<http://127.0.0.1:4000/evidence-model/>. Stop it with Ctrl-C, and run it
again to see later edits.

The model map alone needs none of this: open `guide/map/index.html` in a
browser. After changing the ontology, rebuild the map with
`python guide/map/build.py`.
