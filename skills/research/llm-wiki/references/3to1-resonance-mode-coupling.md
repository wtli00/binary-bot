# 3:1 Resonance Mode-Coupling Mechanism — Lubow (1991)

> Detailed physics of how the 3:1 eccentric inner Lindblad resonance excites disk eccentricity. This is the theoretical foundation for superhump models.

## Core Answer: Can a Circular Disk Become Eccentric Spontaneously?

**No.** Lubow (1991) proved that a perfectly circular disk cannot develop eccentricity:

> "To produce a nonzero eccentricity, we require k = l and l = 0. Therefore, a disk without eccentricity can never obtain an eccentricity. A growth of eccentricity must occur as an instability which proceeds from some initial but possibly small eccentric fluctuation in the disk." (§2.1)

A **seed eccentricity** is required. The 3:1 resonance then amplifies it via mode coupling.

## The Two-Step Instability Cycle

Lubow (1991) identified a mode-coupling mechanism at eccentric Lindblad resonances:

**Step 1 — Tidal response:** The companion's tidal potential Φ_m creates disturbances with periodicity cos[m(θ − Ω_p t)], i.e., (k=m, l=m) modes.

**Step 2 — Coupling with eccentricity:** The existing eccentric perturbation (k=1, l=0) couples with the tidal response to produce a new mode (k=m−1, l=m) with form cos[(m−1)θ − mΩ_p t + ω].

**Step 3 — Wave excitation at resonance:** At the 3:1 radius, this coupling triggers **tightly wrapped, trailing density waves** that propagate inward:

> "The form of the solution is that of a tightly wrapped, two-armed trailing wave pattern that propagates inward, towards the disk center." (§5.2)

Wave angular-time dependence: cos(2θ − 3Ω_p t + ω) — rotates at 3/2 the binary angular speed.

**Step 4 — Wave-eccentricity feedback:** The launched waves couple with the non-resonant tidal response, producing a (k=1, l=0) eccentricity stress with **positive sign** (reinforcing eccentricity):

> "The coupling of these two responses produces a stress that increases eccentricity with growth rate that scales as eΦ²_m." (Abstract)

> "Since λ > 0, we see that the resonance acts to increase eccentricity." (§4)

**Result: Exponential eccentricity growth.**

```
Seed eccentricity (e)
    ↓
Couples with tidal potential Φ₃ → density waves at 3:1 resonance (∝ eΦ₃)
    ↓
Waves couple with non-resonant tidal response → eccentricity stress (∝ eΦ₃²)
    ↓
Eccentricity grows → stronger waves → larger stress → POSITIVE FEEDBACK
```

## Why 3:1 Specifically?

> "The 3:1 resonance is unique in that it is the innermost resonance for which an eccentric Lindblad resonance appears without an overlapping eccentric corotational resonance. This property allows that resonance to easily excite eccentricity. At the 2:1 resonance, the overlapping eccentric corotational resonance can overpower the m = 4 eccentric Lindblad resonance there and cause eccentricity damping or prevent eccentricity growth." (§6)

- **2:1 resonance:** Eccentric corotational resonance overlaps → damps eccentricity → net effect is damping
- **3:1 resonance:** No overlapping corotational damping → Lindblad excitation dominates → eccentricity grows
- **Higher-order (4:1, 5:1):** Growth rate ∝ 1/m, much weaker; disk may not extend that far

## Growth Rate Formula

For m=3 resonance (Lubow 1991, eq. 66):

> "This resonance produces an ideal eccentricity growth rate in the disk λ̇ = 1.05CΩ_p q² r_res / m_six (r₀ − r_h,w)"

- q = mass ratio (M₂/M₁)
- C = correction factor (unity for narrow ring)
- r_res = resonance radius (~0.46a)
- Growth rate ∝ q² — stronger for lower mass ratios

## Angular Momentum Perspective

The 3:1 resonance acts as an **angular momentum → eccentricity converter** (Lubow 1991, eq. 64):

> "λ = [1/(m+1)] × (|J̇|/(e²J))"

For m=3: only **1/4** of angular momentum change converts to eccentricity growth. But exponential growth makes this sufficient.

Physical picture:
- Normal viscous dissipation: removes both energy AND angular momentum → orbit shrinks AND circularizes
- 3:1 resonance: **specifically** converts angular momentum loss into orbital shape change (eccentricity), NOT radial contraction
- The density waves carry angular momentum outward from the resonance zone → the channel for angular momentum extraction

Smith+2007 (3D SPH) confirmed this directly:

> "As the disc becomes eccentric it readjusts to a new equilibrium in which tidal removal of angular momentum is more efficient. This is exactly the premise of the TTI model."

## Critical Condition

The disk must reach r_{3:1} ≈ 0.46a. This requires q < 0.25 (formally), though Murray+2000 showed that for q up to ~1/3, temporary Ṁ reduction can allow disk expansion to reach the resonance.

> "Because of orbital crossings, only for extreme mass ratios q < 1/4 can an interesting resonance, the m = 3 eccentric inner Lindblad resonance, lie within the disk (Paczynski 1977)." (§5)

## Key References

- **Lubow (1991)**, ApJ, 381, 259 — The foundational analytical paper. Mode-coupling mechanism, growth rate formula, wave generation.
- **Whitehurst (1988)**, MNRAS, 232, 35 — First SPH simulation showing disk transformation from circular to eccentric.
- **Hirose & Osaki (1990)** — First analytical attempt (parametric instability via Mathieu equation); Lubow showed collective fluid effects are essential.
- **Murray (1998)**, MNRAS, 297, 323 — SPH confirmation of enhanced tidal torques after eccentricity develops.
- **Osaki (2013)**, PASJ, 65, 50 — TTI model review: "a circular disk is transformed to a slowly precessing eccentric disk."

## Common Misconceptions

1. **"The disk becomes eccentric because tidal forces stretch it."** — Wrong. Tidal forces alone circularize orbits. The 3:1 resonance mode-coupling is required.
2. **"Any disk can become eccentric if it's big enough."** — Wrong. q < ~0.25 is required for the resonance to lie within the tidal truncation radius.
3. **"The eccentricity grows linearly with time."** — Wrong. It grows **exponentially** (λ̇ ∝ e), which is why even 1/4 efficiency is sufficient.
