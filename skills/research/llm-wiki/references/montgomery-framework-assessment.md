# Montgomery Framework (2009–2012) — Critical Assessment

Montgomery constructed a four-part framework for tilted disk retrograde precession, its observable signature (NSH), its origin (lift force), and numerical validation. The logic is cumulative — each paper builds on the previous.

## The Four Papers (Narrative Arc)

```
┌────────────────────────────────────────────────┐
│ Montgomery 2009a (MNRAS 394, 1897)             │
│ "If the disk IS tilted: NSH comes from inner   │
│  annuli (~0.1a) via gas stream overflow"       │
│ 100k-particle SPH, q=0.35–0.55                 │
├────────────────────────────────────────────────┤
│ Montgomery 2009b (ApJ 705, 603)                │
│ "If the disk IS tilted: tidal torque drives    │
│  retrograde nodal precession"                  │
│ Earth-Moon-Sun analogy → analytic ε̂(q,θ)       │
│ Best fit: diff. rotating disk + inner ring     │
├────────────────────────────────────────────────┤
│ Montgomery & Martin 2010 (ApJ 722, 989)        │
│ "The disk tilts BECAUSE of LIFT FORCE"         │
│ Bernoulli principle → pressure differential    │
│ Claims universality; no B/radiation needed     │
├────────────────────────────────────────────────┤
│ Montgomery 2012 (ApJL 745, L25)                │
│ "SPH shows NATURAL tilt → lift is verified"    │
│ 25k particles, q=0.45, α=0.5                   │
└────────────────────────────────────────────────┘
```

---

## Paper 1: Montgomery 2009a (MNRAS 394, 1897) — NSH Atlas and Source

**Question:** If a disk is tilted, where does the NSH light come from?

**Key results:**
- Minimum tilt angle: ≥3–4° for statistically significant NSH
- NSH light source: inner disk annuli at r ≈ 0.1a (NOT the bright spot)
- Mechanism: gas stream overflow → particle migration to inner annuli → energy release waxes/wanes with orbital phase
- Cooling ring (20° tilt): r ≈ 0.27a where gas stream strikes disk face
- Atlas: 6 simulations (q=0.35–0.55, 100k particles), NSH periods and ε̂ values

**Atlas data (Table 1):**

| q | Porb (hr) | P̂ (hr) | ε̂ |
|---|-----------|----------|-----|
| 0.35 | 3.540 | 3.374 | 0.0467 |
| 0.375 | 3.698 | 3.514 | 0.0498 |
| 0.4 | 3.852 | 3.662 | 0.0494 |
| 0.45 | 4.150 | 3.934 | 0.0521 |
| 0.5 | 4.436 | 4.195 | 0.0544 |
| 0.55 | 4.712 | 4.447 | 0.0562 |

**Assessment:** ✅ Solid phenomenological work. Inner annuli as NSH source is testable. **Limitations:** tilt is artificially imposed (paper explicitly declines to address origin); q ≥ 0.35 chosen to avoid PSH but most observed NSH systems have lower q; narrow parameter exploration (fixed M₁, ṁ, α').

---

## Paper 2: Montgomery 2009b (ApJ 705, 603) — Retrograde Precession Theory

**Question:** How does a tilted disk precess?

**Method:** Earth-Moon-Sun tidal torque analogy extended to CV accretion disks. Tidal torque by secondary on misaligned disk → retrograde nodal precession.

**Core analogy:** Earth's equatorial bulge gets torqued by Sun/Moon → spin axis precesses. Similarly, CV tilted disk gets torqued by secondary → retrograde precession.

**Three geometric models:**

| Model | Matches data? |
|-------|---------------|
| Rigid disk | No |
| Differentially rotating disk | Mismatches simulations |
| Diff. rotating disk + inner ring | **Best fit** |

**Assessment:** ✅ Reasonable analytic framework, extends Larwood (1998). The "differentially rotating disk + inner ring" prediction is physically motivated by the 2009a inner annuli finding. **Limitations:** tilt origin not addressed; Smith & Dhillon (1998) mass–period relation limits applicability to main-sequence secondaries.

---

## Paper 3: Montgomery & Martin 2010 (ApJ 722, 989) — The Lift Hypothesis

**Question:** What causes disk tilt? Is there a universal mechanism?

**Central claim:** Lift force — purely hydrodynamic, no magnetic fields or radiation needed — tilts accretion disks in ALL accreting binary systems.

**Physical argument (conceptual chain):**
```
1. Disk rim shape above vs. below midplane is asymmetric
2. Gas stream flows supersonically past disk rim
3. Flow speeds differ above vs. below → Bernoulli → pressure differential
4. Pressure differential across disk face → net force FL2
5. FL2 acts at "center of pressure" (~¾ rd) around line of nodes
6. Balance: FL2 ≥ FL1 (gravitational restoring force)
   → minimum ṁ ≈ 8×10⁻¹¹ M☉ yr⁻¹ to initiate tilt
```

**Critical problems:**

| Problem | Severity | Explanation |
|---------|----------|-------------|
| **Category error** | 🔴 Fatal | Lift is an engineering aerodynamics concept for solid wings. Accretion disk is a fluid; gas stream penetrates/shocks/merges, doesn't "flow around" like air over a wing. |
| **Bernoulli assumptions violated** | 🔴 Fatal | Bernoulli assumes inviscid, incompressible, steady flow. CV gas stream is viscous (SPH α=0.5), compressible (supersonic), and unsteady. |
| **Center of pressure location** | 🟠 Arbitrary | ¾ rd from "laboratory experiments on airfoils" — no justification for fluid disks. |
| **β = 0.9 (velocity ratio)** | 🟠 Free parameter | Velocity ratio above/below disk set to 0.9 to make forces balance — no physical derivation. |
| **Minimum ṁ prediction** | 🟠 Falsified? | ~8×10⁻¹¹ M☉ yr⁻¹ is far below all known NSH system ṁ values. If correct, ALL CVs above this should tilt, yet most do not. |
| **Surface area scaling** | 🟡 Unvalidated | Lift ∝ As = πr²_d, but only a radial swath of the disk is affected by narrow gas stream — internal inconsistency. |

**Assessment:** 🔴 Creative proposal, not an established mechanism. Eq.(9) shows tilt condition depends on β and b/rd — both free parameters tuned to match numbers, not derived from first principles. Claims of universality premature.

---

## Paper 4: Montgomery 2012 (ApJL 745, L25) — SPH "Validation"

**Claim:** "First naturally tilted disk in non-magnetic CVs using SPH"

**Setup:** 25,000 particles, M₁=0.6 M☉, q=0.45, α=β=0.5, Porb=2.86 hr

**Reported:** After hundreds of orbits, disk tilts a few degrees; rim becomes "airfoil-shaped"; NSH at P̂ = 0.950 Porb.

**Severe problems:**

| Problem | Detail |
|---------|--------|
| **q=0.45** | Far above q_crit ≈ 0.25–0.33. Does not extrapolate to real CVs. |
| **α=0.5** | Extremely high viscosity — artificially smooths flow. Real CVs: α ~ 0.1–0.2. |
| **25k particles** | 4× fewer than her own 2009a paper (100k). At numerical noise floor. |
| **Post-hoc ergo propter hoc** | Asymmetric flow AFTER tilt ≠ proof lift CAUSED tilt. Conflates effect with cause. |
| **Cold midplane is artifact** | γ=1.01 → artificial cooling. Not physical. |
| **Tilt ~few degrees** | At noise edge. Murray & Armitage (1998): <1° at higher resolution. |
| **NSH barely detectable** | Only in Fourier transform, not light curves. Null result practically. |
| **Not independently reproduced** | 12+ years, no replication. Not cited in Fragile+2026 SSRv review. |

**Critical logical flaw:** SPH code contains no lift physics — it integrates standard SPH equations. Disk tilts for unknown reasons; Montgomery NAMES it "lift" because post-tilt flow matches the lift picture. Observing phenomenon X and attributing it to mechanism Y ≠ verification of Y.

---

## Verdict

| Component | Status | Usable? |
|-----------|--------|---------|
| 2009a (MNRAS): NSH source | ✅ Solid | Yes — cite for NSH source location |
| 2009b (ApJ): Precession theory | ✅ Reasonable | Yes — cite for precession framework |
| 2010 (ApJ): Lift hypothesis | 🔴 Unproven | With caution — mention as "proposed mechanism" |
| 2012 (ApJL): SPH "verification" | 🔴 Inconclusive | Do NOT cite as verification |

## Pre-2009 Context

**Montgomery 2001 (MNRAS 325, 761):** Analytical expression for apsidal (positive) superhump precession, including dynamical (prograde) and pressure (retrograde) contributions. Established the analytical framework later extended to retrograde precession in 2009b. Not directly relevant to NSH/tilt.

## Better-Motivated Alternatives for Disk Tilt Origin

1. **Tidal induction** (Larwood+1996) — numerically established; disk must exceed ~0.3–0.5 R_RL
2. **Eccentricity-tilt mode coupling** (Lubow 1992) — theoretically sound; unverified numerically

## Usage in Wiki

This reference supports the Critical Assessment section in `queries/eccentric-disk-promotes-tilt.md` and the Disk tilt mechanisms in `concepts/cv-superhumps.md` and `concepts/accretion-disk-tilt-warp.md`. Cite the raw papers:
- `raw/papers/montgomery+2009.md`
- `raw/papers/Montgomery_2009_ApJ_705_603.md`
- `raw/papers/montgomery+2010+tilt_disk.md`
- `raw/papers/Montgomery+2012+tilt_SPH.md`
- `raw/papers/Montgomery+2001+aSH.md`
