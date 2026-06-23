# Conclusion Writing Guide

## Goal

Close the paper with clear takeaways and credible limitations.

## Structure (domain-agnostic)

The 5-part structure below works across domains (ML, astrophysics, biology, etc.) — adapt terminology but keep the skeleton:

1. Restate solved problem and core technical idea.
2. Summarize strongest evidence (experiments, observations, simulations).
3. State practical impact or new insight.
4. Add limitation paragraph.
5. End with concrete future direction.

## Domain adaptation

For ML/CV/NLP papers: use the ML-specific template below. For observational sciences (astrophysics, geophysics, etc.), replace "experiments" with "observations", "datasets" with "data", "baselines" with "existing frameworks/paradigms", and "SOTA" with "established models." The limitation types shift from "technical defect vs scope limitation" to "observational incompleteness vs theoretical framework boundary."

When writing conclusions for cataclysmic variable / accretion disk astrophysics papers, also apply the cv-disk-logic-pitfalls checklist (from `astrophysics-wiki` skill) to the conclusion text — common traps include conflating observed timescales with theoretical predictions, misapplying TTI/DIM to persistent hot-state disks, and presenting speculative mechanisms alongside established ones without qualification.

## Limitation Guidance

Prefer limitations tied to task goal/setting boundaries, for example:

1. Data regime limitation (e.g., only short sequences, single-system study, incomplete phase coverage).
2. Assumption limitation (e.g., controlled viewpoints only, unverified analytic theory).
3. Deployment scope limitation (e.g., specific sensor setup, single wavelength band).

Avoid framing conclusion around fixable implementation flaws unless they critically define your method's scope.

## Distinguish Limitation Types

1. Technical defect: underperforms strong baselines on key metrics or causes unacceptable tradeoff.
2. Scope limitation: bounded by current task setting and still competitive vs. current SOTA.

## Formatting and Style Notes

- **Avoid numbered or bulleted lists** in conclusion paragraphs. Use natural sentence flow with transitional phrases (semicolons, "then", "finally") instead of (i), (ii), ... enumeration. Numbered stages feel like an operations manual, not a conclusion.
- **Don't artificially inflate formality.** If the user's draft says "clues," don't replace it with "lines of evidence." If it says "suggests," don't rewrite as "is indicative of." The user's plain language is intentional and effective — respect it.
- **When the user uses scare quotes on a mechanism** (e.g., "lift"), they are signaling skepticism while keeping it viable. Do NOT reinforce the skepticism with uncited editorial caveats like "though its assumptions have not been independently verified." Let the user's own language carry the weight. If a caveat is warranted, it must be backed by a specific citation.
- **Distinguish observational results from theoretical mechanisms.** When the user supplies possible causes for a phenomenon, check whether each is an observation/correlation (e.g., Suleimanov+2024 "reaching a transition radius") or a theoretical mechanism (e.g., Lubow 1992 mode coupling, Montgomery 2010 lift). Don't flatten them into a single undifferentiated list.

## Template (ML-oriented)

1. This paper addresses [problem] by proposing [method].
2. The key idea is [core insight], which enables [main benefit].
3. Experiments show [main gains] across [datasets/settings].
4. A current limitation is [scope boundary], and extending to [future setting] is an important next step.
