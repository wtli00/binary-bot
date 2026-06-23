# Evidence Quality Checklist for Scientific Wiki Synthesis

When writing or editing concept pages that synthesize across scientific papers, apply this checklist to every claim before committing it to the wiki.

## Claim Classification

Tag each factual claim with its evidence type:

| Label | Meaning | Example |
|-------|---------|---------|
| **[OBS]** | Direct observational measurement | "TT Ari shows NSH with P_sh = 0.1329 d" |
| **[SIM]** | Numerical simulation / computational prediction | "Murray+2000 SPH simulations predict eccentric disk formation" |
| **[THEORY]** | Analytical theory / mathematical derivation | "Lubow 1991 derives the eccentricity growth rate λ ∝ q²" |
| **[INFER]** | Indirect inference from observations | "NSH presence implies disk tilt (mechanism not directly observed)" |
| **[SPEC]** | Speculation / hypothesis without direct support | "Disk tilt may trigger VY Scl low states (no evidence)" |

## Red Flags — Words That Overclaim

These words should be **avoided or qualified** in wiki synthesis unless backed by statistical surveys:

| Word | Problem | Fix |
|------|---------|-----|
| "often", "commonly" | Implies prevalence without quantifying | Name specific systems + note "whether this is common is undetermined" |
| "many" | Vague quantity | List the count or name them |
| "typically", "generally" | Implies a norm without basis | "In the few studied systems..." |
| "shows" / "displays" (for predictions) | Conflates model output with observation | "the model predicts", "simulations suggest" |
| "is" / "are" (for mechanisms) | States unproven mechanisms as fact | "is thought to be", "the leading hypothesis is" |

## Example: Before → After

**Before (overclaimed):**
> VY Scl stars in high state often show negative superhumps → disk is tilted.

**After (properly qualified):**
> Negative superhumps in high state: Best documented in **TT Ari**, where NSH has been the dominant signal across decades of monitoring (Bruch+2019, Suleimanov+2024). **MV Lyr** showed a strong NSH in TESS data — reported as the first such detection for this system (Bruch+2022). Whether NSH is *common* across the VY Scl class lacks systematic survey evidence.

## Theory vs. Observation Checklist

Before finalizing a wiki claim, ask:

1. **Is this from a simulation or from data?** — If simulation, label it explicitly.
2. **How many systems/objects support this?** — If < 5, name them individually.
3. **Has this been confirmed by independent groups?** — Single-group results get `confidence: medium`.
4. **Is the claim about a mechanism or an observation?** — Mechanisms are hypotheses until confirmed.
5. **Would a domain expert challenge this wording?** — If yes, add hedging.

## Integration with Wiki Frontmatter

- Claims mixing [OBS] and [SIM] on the same page → set `confidence: medium`
- Pages with only [SPEC] claims → set `confidence: low` and `contested: true`
- Pages with [OBS] from multiple independent groups → eligible for `confidence: high`
