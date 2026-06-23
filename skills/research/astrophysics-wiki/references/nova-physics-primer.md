# Nova Physics Primer — Key Concepts from Aydi+2020b, Aydi+2024, Shen & Quataert+2022

Consolidated during the 2026-06-17 through 2026-06-20 sessions covering Sokolovsky+2026 and Aydi+2026.

---

## 1. Nova Ejection Mechanisms (Three Layers)

| Mechanism | Driver | Trigger | Timescale |
|-----------|--------|---------|-----------|
| Impulsive ejection | TNR explosive energy + β-decay heating | Degenerate H envelope → thermostat fails | Hours |
| Radiation-driven wind | Continuous nuclear burning → ~L_Edd radiation pressure (Fe opacity bump) | Nuclear burning sustained | Days–months |
| Common-envelope interaction | Companion orbital energy transfer → unbinds envelope | Envelope expands to engulf companion | Same as wind timescale |

### Which dominates depends on WD mass (Shen & Quataert 2022):

- **High-mass WD (≳ 1.2 M⊙)**: Fe bump can launch unbound wind → impulsive + wind sufficient → CE optional
- **Low-mass WD (≲ 0.8 M⊙)**: Fe bump never reaches unbound-wind condition → wind is a "breeze" → MUST rely on CE interaction to eject
- **Symbiotic (low-mass WD + giant companion)**: No CE (giant too far) + wind insufficient → decade-long eruption

Key pitfall: Kato & Hachisu (2011) argued CE is unnecessary because RS Oph (massive WD) ejects without it. But that argument only applies to massive-WD recurrent novae (Shen & Quataert 2022).

### Nova CE ≠ Classical CE

| | Classical CE (CV formation) | Nova CE (Shen & Quataert) |
|---|---|---|
| Envelope source | Companion star overflows Roche lobe | WD surface TNR expands envelope |
| Direction | Inward engulfment | Outward expansion |
| Orbital evolution | Rapid inspiral (ΔP/P large) | Nearly constant (ΔP/P unmeasurable) |
| Timescale | 10³–10⁴ yr (historical) | Days–months (observable!) |
| End state | Close binary (PCEB → CV) | Nova ejecta + quiescent CV |
| Recombination energy | Important (makes ejecta more spherical) | Irrelevant (envelope kept ionized by nuclear-burning WD) |

---

## 2. Degenerate vs Non-Degenerate Hydrogen Envelope

### Why fast novae "explode":
- High-density H layer base → electrons become degenerate
- Degenerate pressure P ∝ ρ^(5/3), independent of T
- CNO burning ignites at ~10⁷ K, ε ∝ T¹⁵⁻²⁰
- Heating → T rises → BUT no expansion (P doesn't respond) → NO adiabatic cooling → runaway → TNR → impulsive ejection

### Why slow novae "simmer":
- Low-mass WD → lower surface gravity → lower base pressure → electrons NOT degenerate
- P ∝ ρT still works → heating → expansion → cooling → thermostat intact
- Gradual, non-eruptive burning → no impulsive ejection
- This is the SAME physics as helium flash in low-mass stellar cores

### Observational consequence:
Non-degenerate → no impulsive ejection → must rely on wind + CE → if companion is dwarf (PGIR22akgylf), CE is available → months timescale. If companion is giant (symbiotic), CE unavailable → decades timescale.

---

## 3. Nova Spectral Evolution (Aydi+2020b, ApJ, 905, 62; Aydi+2024, MNRAS, 527, 9303)

### Old Classification (McLaughlin 1944): Fe II vs He/N as DISCRETE TYPES

Williams (1992): "Fe II novae" (slow, low velocity, Fe II lines) vs "He/N novae" (fast, high velocity, He/N lines).
Disagreement: Williams → different gas origins; Shore → just opacity/ionization changes.

### New Understanding (Aydi+2024): Fe II and He/N are EVOLUTIONARY PHASES

ALL novae go through at least three phases, regardless of speed class:

```
Phase 1: Early He/N → Phase 2: Fe II → Phase 3: Late He/N → Nebular
```

**Phase 1 — Early He/N** (early rise to peak):
- P Cygni lines of H I, He I, N II, N III
- Slow velocities (~few hundred km/s)
- Ejecta: optically thick, hot, dense — He/N have high excitation potentials (~20 eV for He I)
- This is what PGIR22akgylf shows at t₀+10 d (Sokolovsky+2026 §2.3)

**Phase 2 — Fe II** (near peak):
- P Cygni lines of Fe II (multiplets 42, 48, 49) + O I dominate
- He/N lines weaken
- Physics: slow outflow adiabatically cools → Fe II becomes dominant coolant (thousands of low-excitation transitions act as extremely efficient "cooling blanket"). Still optically thick → P Cygni profiles preserved

**Phase 3 — Late He/N** (decline):
- EMISSION lines of He I, He II, N II, N III (no longer P Cygni)
- Fe II lines disappear
- Physics: density drops → optically thin → P Cygni absorption vanishes; high-ionization lines appear (He II needs >54 eV — irradiated by hot WD UV/X-rays)

**Nebular phase:**
- Forbidden lines: [O III] 4959/5007, [N II] 5755, [O II] 7320/7330, high-ionization Fe
- Density n_e ≲ 10⁶ cm⁻³ → metastable levels decay via forbidden transitions
- Coincides with supersoft X-ray source (SSS) emergence

### Why speed class matters:
- Slow novae: Phase 1 lasts days–weeks, Phase 2 lasts weeks–months
- Fast novae: Phase 1 lasts hours–1-2 days, Phase 2 lasts days

### Why "Fe II type" correlates with "slow nova":
Traditional classification catches novae at their FIRST observed spectrum:
- Slow novae: first caught near peak → Phase 2 (Fe II) → classified as "Fe II type"
- Fast novae: Phases 1&2 too fast → first caught in Phase 3 (He/N) → classified as "He/N type"
The classification is an observational artifact of when the nova was discovered.

### Multiple outflows (Aydi+2020b):
- 12/12 novae show: slow P Cygni component (pre-peak) + fast broad emission (post-peak)
- Slow absorption SUPERIMPOSED on fast emission → slow flow is OUTSIDE, fast flow is INSIDE
- Some show third intermediate-velocity component → swept-up shell from fast-slow collision
- Emergence of intermediate component coincides with optical peak + GeV γ-ray detection → not coincidence: shock collision produces both

### Unified picture:
Phase 1: slow outflow (Eq-plane-concentrated CE material); Phase 2: slow outflow cools, Fe II dominates; Phase 3: slow outflow becomes optically thin, fast wind (polar) becomes visible, collision produces shocks. Spectral PHASES reflect opacity/ionization/density evolution, NOT different gas origins.

---

## 4. Iron-Opacity Bump (Shen & Quataert 2022)

### What it is:
At T ~ 1.5–2 × 10⁵ K (~13-17 eV), iron-group elements (Fe, Ni, Cr) are partially ionized (Fe III–Fe VIII). Their M-shell and N-shell electrons produce MILLIONS of densely packed bound-bound transitions + large bound-free cross sections. This creates a MASSIVE peak in opacity κ — orders of magnitude above adjacent temperature regions.

### Why it matters for novae:
Radiation-driven wind requires: local radiation force (= κ × flux/c) > local gravity. The Fe bump is where κ is highest → where wind is most likely to launch.

### The migration (Shen & Quataert 2022):
Fe bump position is set by temperature. As envelope mass decreases (wind carries mass away), the temperature structure changes → Fe bump MIGRATES INWARD.

### Two regimes:
1. **Fe bump OUTSIDE WD Roche lobe** (early): outflow is necessarily shaped by companion → CE interaction dominates → asymmetric, orbital-plane-focused photosphere → photometric modulation POSSIBLE
2. **Fe bump INSIDE WD Roche lobe** (late): mass loss transitions to quasi-spherical, optically thick wind → no binary shaping → modulation DISAPPEARS

### WD mass dependence:
- **High-mass WD (≳1.2 M⊙)**: Fe bump can reach condition for UNBOUND wind → ejects envelope without companion help
- **Low-mass WD (≲0.8 M⊙)**: Fe bump NEVER reaches unbound condition → wind is always a "breeze" → MUST rely on CE

---

## 5. Photosphere vs Nova Shell (Distinction)

**Nova shell** = the ejected MATERIAL itself — a physical entity with mass, velocity, and expansion dynamics. Exists in space regardless of observability.

**Photosphere** = the τ~1 surface within the shell — where photons last scatter. NOT a physical entity; an optical definition depending on density, opacity, and wavelength.

### Key physics at/near peak:
- During rise: photosphere sits at outer edge of expanding envelope → radius grows → brightness rises
- After peak: already-ejected material at large radii becomes too diffuse/transparent → τ~1 surface RETREATS inward → photosphere "detaches" from shell → photosphere shrinks while shell continues expanding
- This is why nova brightness declines after peak — not because mass ejection stopped, but because the photosphere is shrinking

### In PGIR22akgylf context:
- During rise (Sector 55): photosphere = outer boundary of expanding CE envelope → radius ~10-25 R⊙, comparable to binary separation → orbital modulation visible
- After peak (Sectors 74/75): shell material is still out there, but photosphere has retreated → no longer shaped by companion → modulation disappears

---

## 6. Fabian & Pringle (1977) — Spiral Density Pattern & Period Shift

### The setup:
Binary orbits + wind blows outward. Two motions superimposed produce a spiral structure.

### Spiral density pattern — why it's a spiral:
1. Binary companion orbits with angular velocity ω_orb, gravitationally perturbing the radial wind each time it passes a given direction.
2. Each wind fluid element, once ejected, conserves its **specific angular momentum** j = r²ω. After leaving the binary's immediate gravitational influence, ω ∝ 1/r² — the pattern rotates FASTER at small radii, SLOWER at large radii.
3. This angular velocity gradient transforms the binary's periodic perturbation into a **logarithmic spiral** (r ∝ exp(b·θ)) or power-law spiral (r ∝ θ^p with p>1): tightly wound near the binary, progressively looser further out.
4. In the corotating frame of the binary, this is a stationary spiral density pattern. In the inertial frame, it rotates with the pattern angular velocity that varies with radius.

### Scattering surface:
The τ~1 surface within the wind/envelope — where photons last scatter. This is what we observe as the "photosphere." It sits at some radius determined by wind density and opacity. NOT a physical boundary — an optical definition.

### How modulation arises:
As spiral arms (density enhancements) cross the scattering surface → surface locally bulges outward (higher density → τ~1 at larger radius) → larger emitting area → brighter. A deficit → surface dips inward → dimmer. Pattern rotates → periodic brightness modulation at the **local arm-crossing frequency**.

### How period shift arises:
The spiral pattern rotates at DIFFERENT angular velocities at different radii (ω ∝ 1/r² from angular momentum conservation). The period you measure = rotation period of spiral pattern **AT THE RADIUS OF THE SCATTERING SURFACE**, NOT at the binary.

Scattering surface radius EVOLVES as envelope/wind density changes:
- **Early (dense envelope, TESS Sector 55 for PGIR22akgylf)**: scattering surface at LARGER radius → pattern rotates SLOWER there → measured period ~0.1802 d
- **Late (dispersing envelope, ground-based epoch for PGIR22akgylf)**: density drops → τ~1 satisfied at SMALLER radius (scattering surface retreats inward) → pattern rotates FASTER there → measured period SHORTER (~0.1725 d)
- **Even later (Sectors 74/75)**: envelope fully dispersed, photosphere formed in fast spherical wind → spiral pattern gone → no modulation at all

**Critical: P_observed ≠ P_orbital.** You are observing the spiral pattern's pass frequency at the scattering surface, not the binary's orbital motion. The binary orbital period is CONSTANT throughout.

### Why the direction of shift is correct (qualitative check):
Scattering surface retreats inward (ρ↓ → τ~1 at smaller r) → smaller radius → larger angular velocity → shorter period. TESS (0.1802 d → larger radius) vs. ground (0.1725 d → smaller radius). Direction matches the physics.

### The magnitude (4% shift) is not quantitatively modeled:
Sokolovsky+2026 provides no hydrodynamic simulation validating that a 4% period drift naturally emerges from Fabian & Pringle physics. The qualitative argument is correct; the quantitative claim is unvalidated. The ground-based data also have additional systematic uncertainties (diurnal gaps, detrending choices, data rejection) that could contribute to the discrepancy.

---

## 7. Roche Lobe & L2/L3 Plumes

The Roche potential in the corotating frame has three collinear Lagrange points:
- **L1**: Between the stars; defines the Roche lobe boundary; mass transfer occurs through here
- **L2**: Behind the secondary; outer critical surface opens to infinity here; matter can escape as a plume/tail
- **L3**: Behind the primary; symmetric to L2

CE interaction simulations (Ricker & Taam 2012; Pejcha+2016; MacLeod+2018) consistently show:
- Ejected matter concentrated toward orbital plane
- Two tails/plumes extending from L2 and L3
- Non-axisymmetric structure → photosphere formed somewhere in this pattern → if viewed at intermediate inclination → rotational modulation

Figures generated in 2026-06-20 session:
- `/Users/li/AI/CV/roche_lobe_L2_L3.png` — Roche equipotentials with L1, L2, L3 and outflow plumes
- `/Users/li/AI/CV/spiral_density_scattering_surface.png` — Fabian & Pringle spiral pattern + scattering surface schematic

---

## 8. Key Papers Referenced

- **Aydi+2020b**, ApJ, 905, 62: 12 novae, UNIFORM two-flow spectral evolution, third intermediate component = swept-up shell from collision. arXiv:2010.07481
- **Aydi+2024**, MNRAS, 527, 9303: "Revisiting the classics: On the evolutionary origin of the 'Fe II' and 'He/N' spectral classes of novae." Fe II/He/N are EVOLUTIONARY PHASES not discrete types. arXiv:2309.07097
- **Shen & Quataert 2022**, ApJ, 938, 31: Binary interaction dominates mass ejection. Fe bump migration. WD mass threshold ~0.8 M⊙ for CE necessity.
- **Fabian & Pringle 1977**, MNRAS, 180, 749: Spiral density pattern in nova winds. Scattering surface. Period drift without orbital period change.
- **Sokolovsky+2026**, arXiv:2606.12532: TESS detection of 0.1802 d modulation in PGIR22akgylf. CE interpretation.
- **Aydi+2026**, Nature Astronomy, 10, 271: CHARA imaging of V1674 Her (dual orthogonal outflows) and V1405 Cas (delayed ejection, CE phase >50 days).