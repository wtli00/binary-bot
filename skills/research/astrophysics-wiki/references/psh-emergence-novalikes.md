# PSH Emergence in Novalikes and VY Scl Stars: Observational Gap

Synthesized 2026-06-11 from wiki sources. What has (and hasn't) been observed regarding positive superhump onset in novalike variables and VY Scl stars.

## Core Finding: No Observed PSH Emergence "From Nothing" in Novalikes

To date, **no published observations capture the moment when PSH first appears in a novalike variable that previously showed no superhump signal at all.** Only before/after snapshots exist, never the real-time onset.

## What HAS Been Observed

### Category 1: Permanent Superhumpers — Always Present

Systems where PSH is reliably detected whenever searched for with adequate data. No "emergence" to observe.

| System | Type | PSH ref | Notes |
|--------|------|---------|-------|
| V603 Aql | Nova remnant | Patterson+1997 (PASP 109, 468) | PSH present 1980-1991+; PSH↔NSH coexist |
| BK Lyn | Old nova | Bruch+2023 TESSCV II | Permanent pSH |
| TV Col | Intermediate polar NL | Retter+2003 | Permanent superhumper |
| V795 Her | NL | Patterson & Skillman 1994 | Permanent superhumper |

### Category 2: PSH↔NSH Mode Switching — NOT PSH Emergence

These are transitions between superhump types, not PSH from nothing.

| System | Transition | Dates | Reference |
|--------|-----------|-------|-----------|
| **TT Ari** (VY Scl) | NSH → PSH | ~1997–2004 | Skillman+1998 (ApJ 503, L67); Bruch+2019 (MNRAS 489, 2961) |
| **V603 Aql** (nova remnant) | PSH → NSH dominant | 1991–1992 | Patterson+1997 (PASP 109, 468) |

**TT Ari details** (Bruch 2019):
- Dominant NSH for decades before 1997
- PSH appeared ~1997, persisted until ~2004
- Then NSH returned as dominant signal
- This was a **mode switch**, not emergence from a superhump-free state
- Occurred during **high state**, not low state

### Category 3: Transient Superhumpers — Before/After, No Onset

Systems where PSH is seen at some epochs but not others. The actual appearance moment was never caught.

| System | Type | Evidence |
|--------|------|---------|
| **UU Aqr** | Eclipsing NL | PSH detected by Patterson+2005 (PASP 117, 1204) in 2000 data; ABSENT in Bruch (2019a) and TESS (Bruch+2023) |
| **RR Pic** | Old nova | Transient superhumps in TESS (Bruch+2023) |
| **HS 1813+6122** | NL | Transient superhumps (Bruch+2023) |

Bruch (2023, MNRAS 519, 352): "Classifying a system as a transient superhumper is much more straightforward: it is sufficient if SHs are seen at one or several epochs but not at others."

### Category 4: VY Scl Low States — No PSH Observed

| Claim/Source | Status |
|-------------|--------|
| Murray+2000 (MNRAS 315, 707) predicts PSH via Ṁ drop → disk expansion → 3:1 resonance | **Theory only** — no observational confirmation |
| Kato & Uemura (2001, IBVS 5077) claim PSH in BZ Cam low state | **Unconfirmed** — Bruch (2023): "not a trace" in TESS data |
| TT Ari PSH (1997–2004) | Occurred during **high state**, not low state |

Wiki conclusion (vy-scl-stars.md): "No published observations report positive superhumps during VY Scl low states."

## Why Has No Emergence Been Observed?

### Physical: Long Eccentricity Growth Timescales

Smith+2007 (MNRAS 378, 785) 3D SPH simulations:

| q | t_ecc (orbits to reach S(1,0)=0.01) |
|---|--------------------------------------|
| 0.11 | ~771 |
| 0.18 | ~1,271 |
| 0.21 | ~3,189 |
| 0.23 | ~6,090 |
| >0.24 | Never saturates (3D) |

For Porb ~ 3–5 h (typical NL): t_ecc spans **weeks to months** for q ~ 0.2–0.23. Continuous monitoring over this window is required to catch the onset.

### Observational: Requires Lucky Timing

- Need high-cadence, long-baseline photometry spanning the growth window
- TESS sectors (~27 days) are well-suited but haven't yet caught one
- Bruch (2023): "many more superhumpers lurk among those systems which have not yet been systematically investigated"

## Contrast with Dwarf Novae (Not Novalikes)

In SU UMa dwarf novae, PSH emergence during superoutburst IS well-documented:
- Stage A superhumps mark the developing phase
- Ohshima+2014 (PASJ 66, 67): first detection of stage A superhumps in ER UMa-type DNe
- This is a different physical scenario: superoutburst → rapid disk expansion → instant 3:1 resonance contact

### Category 5: Tentative / Unconfirmed PSH in VY Scl Stars (Post-TESS)

Recent additions not in the wiki's concept pages:

| System | Claim | Reference | Status |
|--------|-------|-----------|--------|
| **SRGt 062340.2-265751** | PSH "might be attributed" in one TESS sector | Brink+2026 (arXiv:2601.17477, A&A) | Tentative VY Scl candidate; PSH in only 1 of 3 TESS sectors. NOT a confirmed onset. |

Brink+2026 is currently (as of mid-2026) the closest a VY Scl star has come to showing PSH, but the language is explicitly speculative: "might be attributed to a positive superhump period."

## Why So Few Even Tentative Detections?

arXiv search `"VY Scl" AND "positive superhump"` returns exactly **1 paper** (Brink+2026). Search `"developing superhumps" OR "stage A superhumps"` returns **29 papers — 100% SU UMa dwarf novae**, zero novalikes. This asymmetry is not a search artifact: PSH onset research has been almost entirely confined to the DN superoutburst context.

## Web Search Methodology (2026-06-11)

To verify and extend wiki findings, executed the following searches:

| Source | Query | Results |
|--------|-------|---------|
| arXiv | `"VY Scl" AND "positive superhump"` | 1 paper (Brink+2026) |
| arXiv | `"developing superhumps" OR "stage A superhumps"` | 29 papers, all SU UMa DNe |
| arXiv | `"superhump" AND "appeared" AND "novalike"` | 4 papers (Bruch TESSCV series, Thorstensen+2025, DW UMa) |
| arXiv | `superhump emergence cataclysmic` | 3 papers (DW Cnc micronova, V455 And, Thomas+Wood 2016 NSH) |
| Semantic Scholar | `positive superhump permanent` | 8 papers (Retter+1999 TV Col, Bruch+2022 TESSCV II, etc.) |
| Semantic Scholar | `novalike superhump` | 0 results (API limitation) |

**Bottom line:** Web search confirms wiki findings — PSH emergence is an observational blank in novalikes. No evidence contradicts the null result.

## Key References

- Bruch+2019 (MNRAS 489, 2961): TT Ari 40-year photometry; PSH 1997–2004; NSH otherwise
- Bruch+2023 (MNRAS 519, 352): TESS survey II; Table 4 census; transient vs permanent classification
- Bruch+2023 (MNRAS 525, 1953): TESS survey III; more superhump systems found but no onsets caught
- Brink+2026 (arXiv:2601.17477, A&A): SRGt 062340.2 PSH candidate — tentative, unconfirmed
- Patterson+1997 (PASP 109, 468): V603 Aql PSH→NSH transition; permanent superhumper
- Patterson+2005 (PASP 117, 1204): q_crit study; UU Aqr PSH detection
- Skillman+1998 (ApJ 503, L67): First report of PSH in TT Ari
- Murray+2000 (MNRAS 315, 707): Theoretical prediction of PSH in VY Scl low states
- Smith+2007 (MNRAS 378, 785): 3D SPH eccentricity growth timescales vs q
- Ohshima+2014 (PASJ 66, 67): Stage A superhumps in ER UMa (DN, not NL)
- Kato & Uemura 2001 (IBVS 5077): Claimed BZ Cam PSH — unconfirmed
- Boyd+2017 (MNRAS 466, 726): 16-year DW UMa campaign (eclipsing NL, both NSH and PSH)
