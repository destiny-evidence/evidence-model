# 4. Kinds of result

The parts of the model could be put together in more than one way to say
the same thing. Two coders who wrote the same pre-post study differently
would produce records that cannot be compared. So for each kind of result a
paper reports, the model fixes **one way to write it**. These are called
*shapes*, and the most common ones are checked automatically.

In the figures, each row is a group (an Arm, a subgroup, or the whole
study) and each column a time. A Finding sits to the right of what it
compares; its heavier arrow points at the comparator. A dashed box is
something the paper gives no figures for. The labels and numbers are
illustrative. The full catalogue, with the data behind each figure, is
[docs/shapes.md](../docs/shapes.md).

## A result with no comparison

Prevalence, a descriptive statistic, a qualitative observation.

One Observation on a group, and **no Finding**, because nothing is compared.

![One Arm with one Observation and no Finding.](../docs/img/shapes/1-no-comparison.svg)

When the figure is for the whole sample, pooled across the Arms, the
Observation belongs to the study rather than to any Arm.

![Two Arms with one Observation each, and a third Observation that belongs to the study as a whole. No Finding.](../docs/img/shapes/1-whole-study.svg)

## Between groups

Treatment against control; exposed against unexposed; any groups compared
at the same time.

An Observation of the same Variable at the same time for each group, and a
Finding that compares them, naming the comparison group as comparator.

![Two Arms with one Observation each. A Finding compares the two, and its comparator is the control Arm's Observation.](../docs/img/shapes/2-between-groups.svg)

- **Subgroups.** Girls against boys within one Arm is still between groups:
  each subgroup's Observation sits on the Arm and states its own Population.

  ![One Arm with two Observations, each stating its own Population: girls and boys. A Finding compares the two, and its comparator is the boys' Observation.](../docs/img/shapes/2-between-subgroups.svg)

- **More than two Arms.** One Finding for each contrast the paper reports,
  usually each treatment against control, all sharing the control's
  Observation as comparator. A single Finding across all the Arms, with no
  comparator, only where the paper reports one overall test, as below.

  ![Three Arms with one Observation each. A Finding compares all three and names no comparator.](../docs/img/shapes/2-between-several-groups.svg)

## Change over time

Pre against post, in one group.

**One group, observed more than once**, each Observation at its own
TimePoint. Not one Arm per time point. The comparator is the earlier
Observation.

![One Arm observed at baseline and endline. A Finding compares the two Observations, and its comparator is the baseline.](../docs/img/shapes/3-change-over-time.svg)

## Difference in differences

The change in one group compared with the change in another: the usual
analysis of a controlled before-and-after study, and common in trials that
report baselines.

Always written in two layers. First a change-over-time Finding for each
group. Then a Finding that compares **those two Findings**, with the
comparison group's change as comparator. It reads

```
(treatment: later − earlier) − (control: later − earlier)
```

![Two Arms observed at baseline and endline. Each Arm has a change-over-time Finding whose comparator is its baseline. A third Finding compares the two changes, and its comparator is the control Arm's change.](../docs/img/shapes/4-difference-in-differences.svg)

The two layers are written even when the paper reports only the final
estimate. The change Findings may carry no numbers at all: they are what
says which measurement is subtracted from which.

## Association

A correlation, or a regression of one measure on another, within one group.

An Observation of each Variable, and a Finding that compares them, with no
comparator.

![One Arm with an Observation of each of two Variables. A Finding compares the two and names no comparator.](../docs/img/shapes/5-association.svg)

## A comparison reported without figures

"Scores were significantly higher among women", and no numbers.

Write the shape for the kind of comparison as usual. The Observations say
which group, Variable and time, and carry **no numbers**. The result goes in
the Finding's description, with the sentence from the paper as supporting
text. **Numbers are never worked out from prose.**

![Two Arms whose Observations carry no figures. A between-groups Finding compares them and holds the result in words.](../docs/img/shapes/6-without-figures.svg)

## A comparison against a benchmark

A prevalence against a national rate; a score against a pass mark; a mean
change against zero.

One Observation and one **Benchmark**, a fixed value the study did not
measure. The Finding compares the two, and the Benchmark is its comparator.

![One Arm with one Observation, and a Benchmark. A Finding compares the two, and its comparator is the Benchmark.](../docs/img/shapes/7-against-benchmark.svg)

## Results that have no shape yet

Some designs occur and have no fixed shape: comparisons across more than two
changes, staggered roll-outs and interrupted time series, dose-response
across ordered arms, and the integration of qualitative and quantitative
findings in mixed-methods studies. Until they do, write a Finding with a
name and a description and no comparison type. A record that does not match
a shape is still a valid record.
