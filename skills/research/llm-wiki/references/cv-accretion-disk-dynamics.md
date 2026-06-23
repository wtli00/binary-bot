# CV Accretion Disk Dynamics — Domain Reference

> Condensed knowledge bank for CV physics. Referenced by the llm-wiki skill for domain-specific synthesis.

## Permanent Superhumps vs ER UMa Stars

**Permanent superhumps**: superhumps persisting outside of outburst states. Require a long-lived eccentric disk maintained by continuous 3:1 tidal resonance. This requires the disk to stay at large radius, which only happens in **high-Ṁ systems** (nova-like variables, especially VY Scl in high state). In dwarf novae, the disk instability model (DIM) causes the disk to cool and shrink during quiescence, breaking the 3:1 resonance — so permanent superhumps cannot exist in normal dwarf novae.

**ER UMa stars**: SU UMa-type dwarf novae with extremely short supercycles (19–50 d). Their near-continuous superhumps arise from **frequent superoutbursts**, NOT from a steady-state eccentric disk. Between superoutbursts, the disk does shrink and the superhump signal fades. The physical mechanism is the same tidal instability as in ordinary SU UMa systems — just occurring much more frequently due to high (but not nova-like) mass transfer rates.

**Key distinction**: permanent superhumps = steady-state eccentric disk (NL only); ER UMa superhumps = frequently recurring tidal instability (DN with short supercycle). Do not conflate.

**References**:
- Kato & Kunjaya (1995), PASJ, 47, 163 — ER UMa discovery; Ṁ estimated 7–20× typical SU UMa
- Bakowska et al. (2026), arXiv:2601.16798 — detailed superhump observations (ordinary + late), supercycle evolution 1992–2022
- Kato (2009), PASJ, 61, S1 — comprehensive review §4.9 on ER UMa stars
- Warner (1995), *Cataclysmic Variable Stars* — standard reference for superhump physics
- Whitehurst (1988); Lubow (1991); Hirose & Osaki (1990) — tidal instability / 3:1 resonance theory
- See `references/3to1-resonance-mode-coupling.md` for detailed mode-coupling physics (Lubow 1991)

## 3:1 Resonance Physical Mechanism (Mode Coupling)

The 3:1 resonance is the mechanism by which a circular accretion disk becomes eccentric. Understanding its physics is essential for citing superhump literature correctly.

### Why 3:1? (Lubow 1991, §6)

The 3:1 resonance is unique: it is the **innermost resonance where an eccentric Lindblad resonance appears without an overlapping eccentric corotational resonance**. At 2:1, the corotational resonance damps eccentricity and overpowers the Lindblad drive. Higher-order resonances (4:1, 5:1) have weaker growth rates (∝ 1/m) and disks may not reach them. Only q < 0.25 systems can have disks large enough to reach r_{3:1} ≈ 0.46a.

### Mode-Coupling Instability Cycle (Lubow 1991)

A perfectly circular disk **cannot** spontaneously become eccentric — a small seed perturbation is required. The mechanism is a two-step mode-coupling cycle:

1. **Tidal response**: Companion's tidal potential Φ_m creates (k=m, l=m) disturbance
2. **Couple with eccentricity**: Pre-existing small eccentricity (k=1, l=0) couples with tidal response → new mode (k=m−1, l=m) at resonance, scaling as eΦ_m
3. **Launch density waves**: At 3:1 resonance, this excites tightly-wrapped trailing density waves propagating inward, with periodicity cos(2θ − 3Ω_p t + ω)
4. **Wave-eccentricity feedback**: Launched waves couple with non-resonant tidal response → produces (k=1, l=0) stress that **reinforces** eccentricity (scales as eΦ²_m)

> "The coupling of these two responses produces a stress that increases eccentricity" — Lubow 1991 Abstract

Growth rate: λ̇ = 1.05C Ω_p q² r_res / (r₀ − r_h,w), independent of pressure, viscosity, and self-gravity.

### Angular Momentum → Eccentricity Conversion

The 3:1 resonance acts as an "angular momentum–eccentricity converter":
- Normal viscous dissipation reduces both energy and angular momentum → orbit shrinks and circularizes
- The 3:1 resonance specifically converts angular momentum loss into orbital shape change (eccentricity), not radial contraction
- For m=3: only 1/4 of angular momentum change converts to eccentricity growth (Lubow 1991, eq. 64: λ = [1/(m+1)] × |J̇|/(e²J))
- Launched density waves carry angular momentum outward from resonance — this is the physical channel for angular momentum extraction

### Key Citable Quotes

**Lubow 1991 (ApJ 381, 259):**
> "a disk without eccentricity can never obtain an eccentricity. A growth of eccentricity must occur as an instability which proceeds from some initial but possibly small eccentric fluctuation" (§2.1)

> "The 3:1 resonance is unique in that it is the innermost resonance for which an eccentric Lindblad resonance appears without an overlapping eccentric corotational resonance" (§6)

> "the m = 3 eccentric inner Lindblad resonance likely dominates" (Abstract)

**Whitehurst 1988 (MNRAS 232, 35):**
> "The resultant, tidally elongated disc is not gravitationally stable though, and in frames (e) and (f) the disc has become a precessing, eccentric disc. The switch is effected by the steady collection of the outer disc on to a 1 to 1 resonance with the secondary." (§3.1)

**Murray 1998 (MNRAS 297, 323):**
> "Should the disc encounter the 3:1 eccentric inner Lindblad resonance and become tidally unstable, then tidal torques become much more efficient at removing angular momentum from the disc." (Abstract)

**Osaki 2013 (PASJ 65, 50):**
> "The disk then becomes tidally unstable, and a circular disk is transformed to a slowly precessing eccentric disk." (§3.2)

**Murray 2000 (MNRAS 315, 707):**
> "Almost immediately after mass transfer ceased, the accretion disc became resonant and eccentric." (§4.2, q=0.29 simulation)

## Disk Eccentricity Growth Timescales

When the accretion disk transitions from circular to eccentric (triggering superhumps), the timescale depends on mass ratio q, viscosity ν, and disk temperature H/r. Key findings from numerical simulations:

### Summary Table

| Paper | Method | System type | q range | Typical timescale | Key dependency |
|---|---|---|---|---|---|
| Lubow 1991 | Analytical | Generic | < 1/4 | — | ∝ q² (ideal narrow ring) |
| Murray 2000 | 2D SPH | **VY Scl** (q~0.29) | 0.29–0.33 | ~150–250 orbits | Viscous timescale (disk expansion) |
| Smith+2007 | 3D SPH | **SU UMa / nova-like** | 0.025–0.33 | 400–6000+ orbits | Strongly depends on q; q>0.24 barely grows |
| Kley+2008 | 2D grid | Generic | 0.05–1.0 | 10–1000+ orbits | Strongly depends on ν and H/r |

### Key Original Quotes

**Lubow 1991 prediction (via Smith+2007):**
> "Lubow (1991a) found an analytical expression for the growth rate of the eccentricity, finding it to be proportional to q². This is applied to an ideal narrow fluid ring."

**Smith+2007 — growth rate NOT proportional to q²:**
> "Clearly the eccentricity growth rate of our simulated discs is not proportional to q²."

**Smith+2007 — q dependence of t_ecc (3D SPH, time to S(1,0)=0.01):**
- q = 0.05 → ~427 orbits; q = 0.08 → ~477 orbits; q = 0.11 → ~771 orbits
- q = 0.18 → ~1271 orbits; q = 0.21 → ~3189 orbits; q = 0.23 → ~6090 orbits
- q = 0.24+ → not reached after 8000+ orbits
- Growth rate peaks at q ~ 0.08, steep drop below and above

**Kley+2008 — viscosity dependence:**
> "The growth rate of the eccentricity depends strongly on the magnitude of the viscosity: increasing the viscosity shortens the growth time substantially."
> "For the lowest-viscosity model (ν = 3 × 10⁻⁹), the disk does not attain significant eccentricity in a run time of 1000 orbits."

**Kley+2008 — temperature dependence:**
> "The growth timescale depends on the disk temperature and it is found to be shorter for cooler disks."
> "For the thinnest disks we study with h = 0.02, the e-folding time is around 10 orbits."

**Kley+2008 — mass ratio dependence (contrasts with Smith+2007):**
> "For small q the growth rate increases linearly with q but it slows down at the largest value q = 0.3 plotted. We have performed explorative runs for larger q and find eccentricity growth all the way to q = 1."

This contradicts Smith+2007's 3D result (q > 0.24 no growth). The discrepancy likely arises from 2D vs 3D and inner boundary conditions.

**Murray 2000 — VY Scl scenario (Ṁ drop → disk expansion → resonance):**
> "Almost immediately after mass transfer ceased, the accretion disc became resonant and eccentric."
> "the eccentricity did not decline to zero as expected, but instead stabilized with 0.05 < S(1,0) < 0.07"

### Implications for VY Scl Systems

**⚠️ CRITICAL CORRECTION:** VY Scl low states are NOT characterized by disk expansion. In low states, the disk almost **disappears** (faint/optically thin). Murray (2000)'s scenario (Ṁ drop → disk expansion → 3:1 resonance) is a **hypothetical calculation** demonstrating what *could* happen if Ṁ were shut off, NOT a description of VY Scl low-state physics. Low-state causes may include disk instability, irradiation effects, not necessarily mass transfer decrease.

For eccentricity in VY Scl systems, the relevant state is the **high state** (Ṁ充足, disk intact):
- Disk is on the hot branch (α ~ 0.1–0.3), high viscosity, faster eccentricity growth
- **Smith+2007** 3D SPH results are most relevant: q ~ 0.1–0.2 gives t_ecc ~ 400–1300 orbital periods
- Whether the disk reaches 3:1 resonance depends on mass ratio and tidal truncation radius

**References:**
- Lubow (1991), ApJ, 381, 259 — analytical eccentricity growth rate
- Murray (2000), MNRAS, 315, 707 — VY Scl eccentric disk SPH
- Smith, Haswell, Murray et al. (2007), MNRAS, 378, 785 — comprehensive 3D SPH superhump simulations
- Kley, Papaloizou & Ogilvie (2008), A&A, 487, 671 — 2D grid eccentric disk simulations
- Goodchild & Ogilvie (2006) — analytical growth rates with mode coupling

## NSH Mechanisms: Tilted Disk vs Retrograde Apsidal Precession

Two competing models explain negative superhumps (NSHs) in CVs:

### Model 1: Tilted Disk Nodal Precession (Traditional)

The disk is tilted out of the orbital plane. The line of nodes precesses in retrograde direction, producing a photometric signal with period slightly shorter than P_orb.

**Signal origin (Wood+2007, Paper II):** SPH ray-tracing shows the dominant NSH signal comes from the accretion stream bright spot sweeping across the face of the tilted disk:
> "the dominant physical source of the negative superhump signal is the changing depth of the accretion stream bright-spot in the potential well of the white dwarf primary."

**Key geometric prediction:** NSH signals from opposite sides of the disk are antiphased (180°):
> "negative superhumps observed from opposite sides of the disc will differ in phase by 180°."

**Unresolved problem — tilt origin:** No satisfactory mechanism explains how the disk tilts and maintains tilt against viscous damping:
- Tidal tilt instability (Lubow 1992b): growth rate only a few percent of eccentricity growth rate
- Radiation-driven warping: insufficient torque (Murray & Armitage 1998)
- Viscous damping eliminates tilt unless α ≲ 10⁻⁴ (King et al. 2013)
- Most simulations impose tilt artificially (Wood+2009; Thomas & Wood 2015)

**References:** Wood, Montgomery & Simpson (2000) ApJ 535 L39; Wood & Burke (2007) ApJ 661 1042; Wood, Thomas & Simpson (2009) MNRAS 398, 2110

### Model 2: Retrograde Apsidal Precession (Vallet+2026)

**Proposal:** NSHs arise from retrograde **apsidal** precession of an eccentric disk, without requiring disk tilt.

**Key physics:** Using linear eccentric disk theory (Goodchild & Ogilvie 2006; Lubow 2010):
- Apsidal precession direction is highly sensitive to disk outer radius and H/r
- Pressure effects can drive retrograde precession even in cool disks
- H/r ≲ 0.03 → retrograde precession possible (depending on r_out)

**Low q (SU UMa):** During superoutbursts, disk expansion/heating → inner disk precesses retrogradely (NSH), outer disk progradely (PSH) → allows PSH+NSH coexistence. Differential precession or disk breaking may explain superoutburst dissipation.

**High q (nova-like):** Even though 3:1 resonance formally lies outside tidal truncation radius (q > 0.33), the finite resonance width w_res = (H/r)^{2/3} r_res can still extend into the disk and excite eccentricity. High q generally gives retrograde apsidal precession → explains why NSHs are common in nova-likes.

**Quiescence persistence:** With α = 0.01, H/r = 0.01, t_visc ≈ 6×10⁴ P_orb >> superoutburst interval (~2000 P_orb). Eccentricity can survive between outbursts if α and H/r are small enough.

### Critical Weaknesses of Vallet+2026

1. **No signal origin mechanism:** The theory explains precession direction but NOT what produces the photometric modulation. The tilted disk model has a clear signal (bright spot on tilted disk face). Vallet+2026 provides no ray-tracing or light curve simulation to verify.

2. **No quantitative period comparison:** Does not compare predicted ε₋ with observed NSH period deficits. Only discusses precession direction (prograde vs retrograde), not rate.

3. **Linear theory limitation:** Assumes small eccentricity and fixed Σ ∝ R^{-1/2}. Real disks have nonlinear effects at e ~ 0.1–0.4.

4. **Disk breaking is speculative:** "The differential precession, or even eccentric disk breaking, may lead to the large dissipation" — no hydrodynamic simulation to verify.

5. **High-q resonance width argument may be weak:** w_res = (H/r)^{2/3} r_res is small for thin disks. No estimate of time to reach sufficient eccentricity amplitude.

6. **No 3D simulation validation:** Entirely analytical linear theory. 2D and 3D equations give significantly different precession rates at large H/r.

7. **No antiphased signal prediction:** Wood+2009 showed NSH signals from opposite sides are 180° antiphased. Vallet+2026 doesn't address whether apsidal precession produces the same geometry.

8. **No NSH amplitude discussion:** Doesn't address how accretion stream affects NSH amplitude (Wood+2009: with-stream signal >> no-stream signal).

**References:** Vallet, Martin, Lubow & Lepp (2026), ApJL, 1000, L36; arXiv:2603.02319

## Bibcode Gotchas (CV Literature)

| Wrong bibcode | What it actually is | Correct reference |
|---|---|---|
| `1995PASP..107..307P` | Patterson et al. on RX J19402-1025 (AM Her) | Kato & Kunjaya (1995) PASJ 47, 163 |

Always verify journal abbreviation (PASJ ≠ PASP ≠ PASA), volume, and page before downloading from ADS.
