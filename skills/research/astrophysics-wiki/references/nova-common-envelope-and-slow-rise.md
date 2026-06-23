# Nova Common-Envelope Interaction and Slowly Rising Novae

Reference bank covering nova ejection physics, common-envelope interaction in the nova context, and the observational distinction between dwarf-donor slow novae and symbiotic thermonuclear eruptions. Compiled from analysis of Sokolovsky+2026 (arXiv:2606.12532v1, submitted to PASP) and Aydi+2026 (Nature Astronomy 10, 271, 2026).

## Key Papers

- **Shen & Quataert 2022** (ApJ, 938, 31): Framework for binary interaction in nova mass ejection. Low-mass WDs (≲0.8 M⊙) cannot launch unbound winds — must rely on companion orbital energy. High-mass WDs (≳1.2 M⊙) eject envelopes via continuum-driven winds alone.
- **Sokolovsky+2026** (arXiv:2606.12532v1): TESS detection of 0.1802 d periodic modulation during rise of slow nova PGIR22akgylf (t0+3 to t0+16 d). Modulation disappears by t0+505 d. Interpreted as common-envelope photosphere distorted by binary orbital motion.
- **Aydi+2026** (Nature Astronomy 10, 271): CHARA/MIRC-X near-IR interferometry of V1674 Her (very fast, 2–3 d post-eruption) and V1405 Cas (very slow, 53–67 d post-eruption). V1405 Cas photosphere radius ~0.85 AU at t0+53 d → envelope still engulfs binary. By t0+67 d, >50% flux resolved out → delayed ejection.
- **Fabian & Pringle 1977** (MNRAS, 180, 749): Binary imprints spiral density pattern on outflowing wind; observed period can differ from orbital period as scattering surface evolves.
- **Ivanov 1978** (Soviet Astronomy Letters, 4, 141): Similar model — binary-modulated wind produces periodic variations at photometric scattering surface, not directly at binary.
- **Chomiuk+2014** (Nature, 514, 339): Multi-outflow model for nova γ-ray emission — slow orbital-plane flow + fast polar wind → shocks.
- **Aydi+2020** (ApJ, 905, 62): Spectroscopic evidence for multiple distinct outflows in novae.

## Nova Common-Envelope Interaction (Shen & Quataert Framework)

### How it differs from classical CE (CV formation)

| | Classical CE (CV formation) | Nova CE (Shen & Quataert 2022) |
|---|---|---|
| Envelope source | Companion star (giant/AGB) overflows Roche lobe | White dwarf — thermonuclear runaway expands H envelope |
| Expansion direction | Inward engulfment (companion envelope fills lobe) | Outward expansion (WD envelope pushes out) |
| Orbital evolution | Rapid inspiral, dramatic P_orb decrease | P_orb roughly constant (ΔP/P < few %) |
| Energy source | Orbital gravitational energy → unbind envelope → orbit shrinks | Nuclear burning + orbital energy → unbind envelope → orbit nearly unchanged |
| Observable timescale | 10³–10⁴ yr (historical, not directly observed) | Days–months (TESS + CHARA directly observed) |
| End state | Close detached binary (PCEB → CV progenitor) | Nova ejecta + quiescent CV |

### Physical steps (nova context)

1. WD surface H-envelope undergoes TNR → expands but remains gravitationally bound to WD (does NOT reach escape velocity)
2. Envelope radius grows to exceed binary separation → companion star is physically inside the envelope ("common-envelope configuration")
3. Companion orbits within the envelope → gravitational torques transfer orbital energy to envelope gas → helps unbind envelope
4. Low-mass WDs: this orbital energy input is ESSENTIAL for ejection (radiation-driven wind alone insufficient)
5. High-mass WDs: iron-opacity bump can drive unbound wind without companion help

### Observational signatures

- **Direct spatial**: Compact photosphere (~AU scale) persisting well past impulsive-ejection expectation (Aydi+2026 for V1405 Cas)
- **Time-domain**: Orbital-period photometric modulation during rise phase, disappearing after envelope dispersal (Sokolovsky+2026 for PGIR22akgylf)
- **Timing**: GeV γ-rays delayed until after envelope is ejected (V1405 Cas: γ-rays at t0+64–76 d, CHARA shows ejection between t0+55 and t0+67 d)

### What Aydi+2026 actually measured vs inferred

- **Direct measurement**: V1405 Cas H-band photosphere angular diameter 0.99±0.02 mas at t0+53 d → physical radius ~0.85 AU (Gaia distance 1.73 kpc). Center source >95% of total flux.
- **Strong inference**: Envelope was NOT impulsively ejected at t0 — free expansion at observed P Cygni velocities would give 23–46 AU by t0+53 d, 25–50× larger than observed.
- **Moderate inference**: Envelope ejection was delayed until after t0+55 d (center source drops to ~45–50% by t0+67 d).
- **Weaker inference**: Orbital energy transfer DROVE the ejection — consistent with Shen & Quataert but no independent measurement of energy transfer efficiency.

## Nova Shell vs Photosphere

From Sokolovsky+2026 Introduction (lines 99–106):

- **Nova shell**: The physical material (gas) ejected from the WD. Has mass, velocity, expands inertially. Exists in space whether or not it emits detectable radiation.
- **Photosphere**: The τ~1 surface within the shell — where photons last scatter. Defined by density and opacity, NOT by material boundary. Optical definition, not physical entity.

### The detachment process

1. **Rise phase**: Nuclear burning drives wind. High mass-loss rate → high density at all radii → photosphere pushed outward, coincident with shell front. R_ph increases → luminosity rises → optical maximum.
2. **Post-peak**: Mass-loss rate declines as nuclear fuel depletes. Already-ejected material at large radii becomes too diffuse for τ~1 → photosphere DETACHES from shell and RETREATS inward.
3. **Key**: "while the nova shell continues its expansion, the photosphere detaches from it and starts to shrink" — shell always expands; photosphere shrinks post-peak.

This is why PGIR22akgylf modulation disappears by Sector 74/75: by then the photosphere has retreated away from the binary orbit plane — the shell material is still expanding but the τ~1 surface no longer carries orbital asymmetry.

### Implication for Fabian & Pringle (1977) mechanism

The spiral density pattern imprinted on the outflow exists in the SHELL material. But the photometric modulation is observed only where this pattern crosses the PHOTOSPHERE. As the photosphere position evolves (detaches, retreats), the observed period can drift — the spiral pattern rotates at different angular speeds at different radii — while the underlying binary orbital period remains fixed. This explains the 4% period difference between TESS (0.1802 d, t0+3–16 d) and ground-based I-band (0.1725 d, t0+25–57 d) in PGIR22akgylf.

## Distinguishing Dwarf-Donor Slow Novae from Symbiotic Thermonuclear Eruptions

Both can show slow optical rise over months. Observational discriminants:

### Decisive (if data available)

| Criterion | Dwarf-donor slow nova | Symbiotic eruption |
|---|---|---|
| Orbital period | Hours (P_orb < ~1 d) | Hundreds to thousands of days |
| Quiescent spectrum | Blue continuum + Balmer emission + He II → CV spectrum | Composite: hot WD + cool giant TiO bands + strong nebular lines ([O III], [Ne V]) |
| Quiescent luminosity | M_V ~ +4 to +10 | M_V ~ −1 to +2 (giant dominates) |

### Strong (some ambiguity)

| Criterion | Dwarf-donor | Symbiotic |
|---|---|---|
| Eruption duration | Months | Years to decades (Z And type) |
| SSS phase duration | Months | Years (larger H envelope mass) |
| Pre-explosion IR excess | None (typical CV) | Strong (giant + dust) |

Note: "Embedded novae" (e.g., V407 Cyg, RS Oph) are fast classical novae IN symbiotic binaries — they defy the duration criterion. So time scale alone is NOT decisive.

### For PGIR22akgylf specifically

Sokolovsky+2026's argument for dwarf donor rests on:
1. **P_mod = 0.1802 d** (or 2×) → geometrically excludes giant companion (R_giant >> a for such short P)
2. **133 d rise** → within classical slow nova range, far shorter than symbiotic decades
3. **Modulation disappears by t0+505 d** → envelope fully ejected, SSS phase limited (months, not years)

Weakness: P_mod is not independently confirmed as P_orb. If the modulation is NOT orbital (e.g., wind pattern period), the geometric constraint on donor type collapses. Also, high extinction (A(V)=9.22) prevents quiescent spectroscopy.

## The Sokolovsky+2026 → Aydi+2026 Evidence Chain

These two papers form complementary lines of evidence for the Shen & Quataert (2022) framework:

- **Aydi+2026**: Direct SPATIAL evidence — CHARA resolves compact (~0.85 AU) photosphere at t0+53 d in V1405 Cas, proving delayed ejection
- **Sokolovsky+2026**: Direct TEMPORAL evidence — TESS detects orbital modulation at t0+3–16 d in PGIR22akgylf, tracing common-envelope geometry

They use different techniques on different targets, converging on the same physical picture: slow novae experience a common-envelope phase lasting weeks to months, with the binary orbit imprinting observable signatures on the expanding photosphere.

## Kato & Hachisu (2011) Counter-Argument and Its Resolution

**The counter-argument**: If companion friction drives mass ejection, nova light-curve shape should correlate with P_orb. But RS Oph (P_orb=456 d, giant donor, photosphere never reaches companion) and U Sco (P_orb=1.23 d, companion deeply engulfed) evolve at similar speeds.

**Resolution via Shen & Quataert (2022)**: The counter-argument is drawn from RECURRENT NOVAE, which host near-Chandrasekhar-mass WDs. Such massive WDs readily launch unbound optically thick winds and eject envelopes without companion help. The companion's role is mass-DEPENDENT: negligible for massive-WD fast novae, decisive for low-mass-WD slow novae. The nova speed class ↔ WD mass relation (Prialnik & Kovetz 1995; Yaron+2005; Kato & Hachisu 2015) makes slow novae a natural population to search for common-envelope signatures.