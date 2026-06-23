# CV Accretion Disk Parameters: α and H/R Reference Values

Quick-reference for nova-like / high-state CV disc parameters. All values sourced from wiki papers with original citations.

## α (Shakura-Sunyaev Viscosity Parameter)

### Hot State (outburst / nova-like high state)

| Source | α_hot | Method |
|--------|-------|--------|
| Hameury (2020) review, §3.2 (line 502) | **0.1 – 0.2** | DIM standard: "α_c ≈ 0.02–0.04 and α_h ≈ 0.1–0.2" |
| Kimura thesis, §5.3.4 (lines 7087, 7094) | **0.3** | Used in tilted disc DIM simulations: "α_hot = 0.3" |
| Murray & Armitage (1998) (line 43) | **~0.1** | V603 Aql: "high Ṁ, hot disc, α ∼ 0.1" |
| Murray & Armitage (1998) (line 119) | **~0.1** | SPH simulation effective α: "α ≈ 0.1... appropriate for nova-like systems" |
| Scaringi et al. (2017) (line 751) | **~0.1** | Assumed for viscous timescale calculation |

### Cold State (quiescence)

| Source | α_cold | Method |
|--------|--------|--------|
| Hameury (2020) review, §3.2 (line 502) | **0.02 – 0.04** | DIM standard |
| Kimura thesis, §5.3.4 (line 7087) | **0.03** (with radial dependence) | "α_cool = 0.03 (r/r_tidal)^{0.5}" |

### Observational Constraints (Hameury 2020, lines 479–500)

> "Observations however indicate that α is of order of 0.1 or more during outbursts (Smak, 1999; King et al., 2007; Kotko and Lasota, 2012), and that α is much smaller during quiescence (Cannizzo et al., 1988; Cannizzo et al., 2012). The estimates of α during outbursts were obtained by comparing the observed relation between the decay time and the orbital period with predictions from the DIM."

**Key references for α constraints:**
- Smak (1999) — dwarf nova decay times → α_hot
- King, Pringle & Livio (2007, MNRAS 376, 1740) — "How big is alpha?"
- Kotko & Lasota (2012) — α from DIM fits
- Cannizzo et al. (1988, 2012) — recurrence times → α_cold

## H/R (Disc Aspect Ratio)

### Values Used in Simulations / Models

| Source | H/R | Context |
|--------|-----|---------|
| Murray & Armitage (1998) (line 100) | **~0.05** | c_s = 0.05 dΩ_orb → H/r ≈ 1/20. SPH simulation of CV tidal instabilities |
| Vallet et al. (2026) (line 421) | **0.02** | Retrograde apsidal precession model, q = 0.1 |
| Nixon et al. (2013) (line 272) | **0.01** | "H/R ≃ 0.01 at the inner edge of the disc" (for tearing simulations) |
| Doğan et al. (2015) (line 367) | **0.01** | Circumprimary disc tearing simulations |
| Scaringi et al. (2017) (lines 751–756) | **0.1** (assumed, high) | "H/R ≈ 0.1, which is plausible if the inner regions of the disc are no longer geometrically thin... **Theoretical models of accretion disks around white dwarfs predict a much lower value**" |

### Standard α-Disc Model Predictions

For a steady-state Shakura-Sunyaev disc around a white dwarf:
- H/R scales as ~Ṁ^{1/4} r^{1/8} (weak radial dependence)
- Typical values at outer disc: H/R ~ 0.02–0.05 for high-state CVs
- Inner disc can be thicker due to radiation pressure (at high ṁ)

### Composite Parameter α(H/R)²

Scaringi et al. (2022c) (line 264): "α(H/R)² ≈ 0.01" — used for viscous timescale estimates. This combination is more robustly constrained than either parameter individually.

## Quick Reference for J0727 Analysis

For a nova-like CV in high state:
- **α ≈ 0.1 – 0.3** (hot branch)
- **H/R ≈ 0.02 – 0.05** (standard thin disc)
- **α(H/R)² ≈ 0.01** (viscous timescale parameter)

These values place CV discs in the **diffusive regime** (α > H/R) for warp propagation, meaning warps propagate diffusively rather than as waves. This is important for disc tearing/breaking analysis (cf. Held & Ogilvie 2025 who study the wave-like regime).
