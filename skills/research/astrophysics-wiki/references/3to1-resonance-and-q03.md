# 3:1 Resonance Radius and Mass Ratio Constraints

## Resonance Location

From Kepler's third law: Ω(r) = 3 Ω_orb → r/a = (1/3)^{2/3} ≈ 0.48

Wiki sources consistently give r_{3:1} ≈ 0.46a:
- Osaki (2013, PASJ 65, 50): "R_{3:1} ≈ 0.46A" (§3.2)
- Osaki (1996, PASP 108, 39): "r_{3:1} ≈ 0.46A"
- Lubow (1991, ApJ 381, 259): "This resonance occurs at disk angular frequency to binary orbital angular frequency ratio of 3:1" (§5)

## Why 3:1 is Special

Lubow (1991, ApJ 381, 259) §6:
> "The 3:1 resonance is unique in that it is the innermost resonance for which an eccentric Lindblad resonance appears without an overlapping eccentric corotational resonance. This property allows that resonance to easily excite eccentricity. At the 2:1 resonance, the overlapping eccentric corotational resonance can overpower the m = 4 eccentric Lindblad resonance there and cause eccentricity damping or prevent eccentricity growth."

- **2:1 resonance**: eccentric corotational resonance overlaps → damps eccentricity → not useful
- **3:1 resonance**: no overlapping corotational damping → eccentricity grows
- **Higher-order resonances** (4:1, 5:1...): growth rate ∝ 1/m, much weaker

## Mass Ratio Constraint

Standard theory: q < 0.25 required for disc to reach 3:1 resonance.

Lubow (1991) §5 (quoted via wiki queries/3to1-resonance-physical-mechanism.md line 58):
> "Because of orbital crossings, only for extreme mass ratios q < 1/4 can an interesting resonance, the m = 3 eccentric inner Lindblad resonance, lie within the disk (Paczynski 1977)."

For q = 0.3:
- R_RL/a ≈ 0.462 × [q/(1+q)]^{1/3} ≈ 0.29
- R_tide ≈ 0.87 R_RL ≈ 0.25a
- r_{3:1} ≈ 0.46a >> R_tide → disc cannot reach resonance by standard theory

## BUT: Observations Show q ≈ 0.3 Systems DO Have Superhumps

Patterson (2005, PASP 117, 1204) lines 2593–2595:
> "DW UMa and UU Aqr are of particular interest, since they have a fairly high q (near 0.3) and yet show well-defined superhumps with ε not quite at the top of the range."

Wood (2009, MNRAS) lines 968–977:
> "In the absence of an accretion stream, only systems with mass ratios q ≥ 0.30 display a negative superhump signal... Near q = 0.30, most of the mass in the simulated discs is near the 3:1 resonance orbit"

## How High α Enables Disc to Reach 3:1 Resonance at High q

Lubow (2026) line 432 (from wiki):
> "But with α = 0.1 and 0.2, the disk did reach [the 3:1 resonance]"

High viscosity helps the disc overcome tidal truncation and expand to the 3:1 resonance even when q > 0.25. This is the key mechanism enabling PSH in J0727 (q = 0.3, VY Scl high state, α ≈ 0.1–0.2).

## Implications for Disc Tearing (Doğan+2015)

If disc extends to 0.46a and R_break ≈ 0.35a (for q=0.3, θ=45°), then R_break < R_disc → tearing is viable. See `references/dogan2015-j0727-physical-argument.md`.
