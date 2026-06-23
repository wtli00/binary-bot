# Doğan+2015 Applicability to J0727: The q=0.3 + 3:1 Resonance Argument

## The Key Insight

Doğan+2015's disc tearing mechanism becomes viable for J0727 when properly accounting for the mass ratio (q = 0.3) and the fact that the disc must extend to the 3:1 resonance radius.

## Physical Argument Chain

### Step 1: J0727 has an eccentric disc → disc reaches 3:1 resonance

PSH (positive superhumps) are observed BEFORE NSH appears. PSH requires the disc to be eccentric, which happens via the 3:1 eccentric Lindblad resonance (Lubow 1991, Whitehurst 1988). Therefore the disc outer radius must exceed r_{3:1} ≈ 0.46a.

### Step 2: High viscosity enables the disc to reach 0.46a even at q=0.3

Standard theory says q < 0.25 is required for the disc to reach the 3:1 resonance (Paczynski 1977; Lubow 1991). For q = 0.3, the Roche lobe is R_RL ≈ 0.29a, and tidal truncation gives R_tide ≈ 0.25a — well below 0.46a.

BUT: J0727 is a VY Scl star in high state with α ≈ 0.1–0.2. High viscosity helps the disc overcome tidal truncation and expand further. Lubow (2026) confirmed: "with α = 0.1 and 0.2, the disk did reach [the 3:1 resonance]" (line 432).

Observationally, Patterson (2005) notes systems with "fairly high q (near 0.3) and yet show well-defined superhumps" (line 2594). Wood (2009) SPH simulations show "near q = 0.30, most of the mass in the simulated discs is near the 3:1 resonance orbit" (line 976).

### Step 3: With disc extending to ~0.46a, R_break falls INSIDE the disc

Doğan+2015 breaking radius (equation 9):

    R_break ≳ 0.16a × (α/0.1)^{1/3} × (H/R / 0.01)^{1/3} × (M₁/M₀)^{1/3} × (sin2θ)^{-1/3}

For J0727: α ≈ 0.1, H/R ≈ 0.03, q = 0.3 → M₁/M₀ = 1/q ≈ 3.33

    R_break ≳ 0.16a × 1 × 1.44 × 1.51 × (sin2θ)^{-1/3}
           ≈ 0.35a × (sin2θ)^{-1/3}

| θ | (sin2θ)^{-1/3} | R_break |
|---|----------------|---------|
| 30° | 1.26 | 0.44a |
| 45° | 1.00 | 0.35a |
| 60° | 1.05 | 0.37a |

Since R_disc ≈ 0.46a > R_break ≈ 0.35–0.44a, **the disc extends beyond the breaking radius → tearing is possible**.

### Step 4: Even without full tearing, eccentricity enhancement occurs

Doğan+2015 θ=60° case (lines 406–413): disc doesn't fully tear but "the outer regions of the disc become quite eccentric. The inner and outer disc interact strongly at pericentre, causing enhanced dissipation and merging the two rings into a single eccentric disc."

This eccentricity-driven enhanced dissipation does NOT require full disc tearing — just sufficient tilt to affect the outer disc via precession torque.

### Step 5: Timeline consistency

- Lubow 1992 tilt growth: λ_i ≈ 0.02 λ_e → tilt takes ~50× longer to develop than eccentricity
- J0727: PSH appears first, NSH appears hundreds of days later → consistent with λ_i/λ_e ≈ 0.02
- Once tilt reaches sufficient amplitude → Doğan+2015 mechanism activates → enhanced dissipation → collapse

## What This Explains

- **Disk collapse**: Enhanced dissipation from eccentric inner-outer disc interaction at pericentre
- **Symmetric burst**: Shock-heated material from dissipation event, isotropic energy release
- **Timing**: Tilt must grow sufficiently before mechanism activates → explains the delay

## What Remains Unexplained

- **Why only one collapse event**: Doğan+2015 θ=60° shows Kozai-Lidov cycles → should be periodic. J0727 may only show the first cycle, with subsequent reorganization preventing recurrence.
- **Collapse magnitude**: Doğan+2015 accretion enhancement is only ~few×, not orders of magnitude. J0727's collapse may be more dramatic if the entire eccentric disc participates.
- **Burst profile**: The kilonova-like symmetric profile needs more detailed modeling.

## Critical Difference from Previous Assessment

Previous conclusion in this skill: "Disk tearing (Doğan+2015) is marginally possible for CV parameters but would produce ring formation and variable accretion, not a single symmetric burst."

Updated conclusion: With q = 0.3 and disc reaching the 3:1 resonance at 0.46a, the breaking radius (0.35–0.44a) falls INSIDE the disc. Doğan+2015's mechanism is not just "marginally possible" but **viable**. The eccentricity-driven enhanced dissipation (θ=60° case) provides a natural mechanism for disc collapse without requiring full tearing.
