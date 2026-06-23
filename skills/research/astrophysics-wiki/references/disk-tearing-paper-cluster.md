# Disk Tearing / Breaking Paper Cluster

Three foundational papers on tidally induced disk warping, breaking, and tearing. Read in this order for logical progression. Additional papers from web search appended below.

## 1. Larwood et al. 1996 (MNRAS 282, 597–613)

**"The tidally induced warping, precession and truncation of accretion discs in binary systems: three-dimensional simulations"**

- **Scope**: 3D SPH simulations of non-coplanar accretion discs in binaries. Circumprimary disc perturbed by companion.
- **Key parameters explored**: D/R (3–4), mass ratio (1, 0.3), initial inclination δ (π/4, π/2), Mach number 𝒜 (10–50)
- **Key results**:
  - Low Mach number (𝒜 ≲ 25): mild warp, tidal truncation, near rigid-body retrograde precession
  - High Mach number (𝒜 ≳ 30): severe warping; 𝒜 = 50 → disc disruption by differential precession
  - Tidal truncation operates effectively even for non-coplanar discs ("only marginally affected by lack of coplanarity")
  - Inclination evolves on viscous timescale (long), not precession timescale
- **Precession frequency**: ω_p/Ω(R) ∝ (R/D)³ (M_s/M_p) cos δ (equation 22)
- **Relevance to J0727**: Establishes that tidal torques can induce tilt in circumprimary discs. Critical Mach number 𝒜 ~ 30 separates coherent warped discs from disrupted ones. The tilted disc in J0727 may undergo similar differential precession if thin enough.

## 2. Nixon, King & Price 2013 (MNRAS 434, 1946–1954)

**"Tearing up the disc: misaligned accretion on to a binary"**

- **Scope**: SPH simulations of misaligned **circumbinary** discs. Extends Nixon et al. (2012b, black hole Lense-Thirring tearing) to binary systems.
- **Key physics**: Compare precession torque G_p vs viscous torque G_ν. When G_p ≳ G_ν → disc tears into distinct planes.
- **Breaking radius**: R_break ∝ μ^{1/2} |sin2θ|^{1/2} (H/R)^{-1/2} α^{-1/2} a (equation 9). For typical SMBH parameters: R_break ~ 50a.
- **Key results**:
  - Disc tears for almost all inclinations except θ = 0, π (coplanar)
  - Accretion rate enhanced by up to **10⁴** compared to coplanar prograde disc
  - Prograde vs retrograde asymmetry: resonances hold out prograde gas, no resonances for retrograde
  - 45° < θ < 135°: angular momentum cancellation → dynamical infall
  - Geometric proof: l · l' = cos(2θ), need 2θ > 90° for direct AM cancellation
- **Relevance to J0727**: Low direct relevance — this is circumbinary tearing, not circumprimary. But the angular momentum cancellation geometry is general physics. The 10⁴ accretion rate enhancement is for circumbinary, not applicable to CV scales.

## 3. Doğan, Nixon, King & Price 2015 (MNRAS 449, 1251–1258)

**"Tearing up a misaligned accretion disc with a binary companion"**

- **Scope**: SPH simulations of misaligned discs **around one component** of a binary (circumprimary). This is the closest geometry to CVs.
- **Breaking radius**: R_break ≳ (4α / sin2θ)^{1/3} (H/R)^{1/3} (M₁/M₀)^{1/3} a (equation 8, simplified)
- **Key difference from Nixon+2013**: R_break is the radius **outside which** the disc breaks → tearing from **outside in** (opposite of Lense-Thirring and circumbinary)
- **Key results by inclination**:
  - θ = 10°: mild warp → alignment to binary plane in ~20 orbits. Vertical viscosity (α₂ ≈ 52) dominates, prevents breaking.
  - θ = 30°: outer disc breaks off → independent outer ring. Min break radius 0.205a.
  - θ = 45°: strongest tearing. Breaks into 2, then 3 planes. Min break radius 0.195a. Factor 1.05 ratio matches prediction.
  - θ = 60°: **Kozai-Lidov mechanism** in fluid disc (first confirmed, citing Martin et al. 2014). Antiphase oscillations in inclination and eccentricity. Highly variable accretion (~3 orders of magnitude).
- **Wave-like regime**: H/R = 0.05, α = 0.01 → disc does NOT tear, precesses as solid body (cf. Larwood+1996). Wave communication time (1.3 orbits) < precession time (6.4 orbits).
- **Her X-1 check**: Wijers & Pringle parameters give sin2θ > 1.7 (impossible) → no tearing expected, consistent with observed solid-body precession.
- **Relevance to J0727**: Most geometrically relevant (circumprimary disc). For q=0.3 with disc reaching 3:1 resonance at ~0.46a (enabled by high α ≈ 0.1–0.2 in VY Scl high state), R_break ≈ 0.35a falls INSIDE the disc → tearing IS viable. The θ=60° case (eccentricity-driven enhanced dissipation without full tearing) provides a natural mechanism for J0727's disc collapse. See `references/dogan2015-j0727-physical-argument.md` for the complete argument chain.

## Cross-Paper Synthesis

| Feature | Larwood+1996 | Nixon+2013 | Doğan+2015 |
|---------|-------------|------------|------------|
| Disc geometry | Circumprimary | Circumbinary | Circumprimary |
| Breaking direction | N/A (no breaking observed) | Inside-out | **Outside-in** |
| Communication regime | Pressure waves (thick disc) | Viscous (thin disc) | Both tested |
| Accretion enhancement | Not measured | ~10⁴ | ~few |
| Kozai-Lidov | No | No | **Yes (θ=60°)** |
| Key equation | ω_p (eq. 22) | R_break (eq. 9) | R_break (eq. 7,8) |
| Relevance to CV | Precession framework | Low | Highest |

## Additional Papers (from web search, 2026-05-27)

### 4. Nixon & Salvesen 2013 (MNRAS 437, 3994)
**"A physical model for state transitions in black hole X-ray binaries"**
- Proposes disc tearing (Lense-Thirring) as explanation for X-ray binary state transitions
- When LT precession > local viscosity → disc breaks → dynamic accretion → state change
- Implications for QPOs, disc-jet-corona coupling
- **Not applicable to CVs** (requires spinning BH), but conceptually: tilt → tearing → state transition is the same logical chain

### 5. Raj & Nixon 2021 (ApJ 909, 81)
**"Disc tearing: implications for black hole accretion and AGN variability"**
- Warp instability near inner edge → quasi-periodic eruptions (QPE) in GSN 069, RX J1301.9+2747
- Warp at larger radii → accretion rate varies on changing-look AGN timescales
- "the disc being significantly warped, leading to disc tearing" explains variability
- **Key conceptual link**: tilt/warp → tearing → accretion variability on observable timescales

### 6. Held & Ogilvie 2025/2026 (MNRAS, doi:10.1093/mnras/stag245)
**"Disc breaking and parametric instability in warped accretion discs"**
- Wiki entry: `raw/papers/Held+Ogilvie+2025+disc_breaking_warped.md`
- PDF: `raw/papers/pdf/Held+Ogilvie+2025+disc_breaking_warped.pdf`
- First local (shearing box) simulations of disc breaking in warped disc (wave-like regime, α < H/R)
- ψ_max ≳ 1 → disc breaks into ~4 rings on ~20 orbit timescale, gaps ~10H
- Mechanism: shocks from warp steepening → enhanced dissipation → gap opening
- ψ_max ≲ 1 → parametric instability (no breaking), warp propagates as bending wave
- **Key microphysics**: establishes HOW warps lead to breaking at the local level

### 7. Murray & Armitage 1998 (MNRAS 300, 561–571)
**"Tilted accretion discs in cataclysmic variables: tidal instabilities and superhumps"**
- Wiki entry: `raw/papers/Murray+Armitage+1998+tilted_disc_CV.md`
- PDF: `raw/papers/pdf/Murray+Armitage+1998+tilted_disc_CV.pdf`
- 3D SPH of CV tidal instabilities; confirms eccentric instability at 3:1 resonance → PSH
- **BUT**: "we find no evidence that the companion gravitational tilt instability can grow fast enough in a fluid disc to create a measurable inclination"
- **Critical challenge**: Lubow 1992 mode coupling may not actually work in CV fluid discs. If true, J0727's tilt must come from a DIFFERENT mechanism (stream-disk impact, radiation warping, magnetic torques).

## Connection to J0727 Observations

J0727 timeline: PSH (eccentricity) → hundreds of days delay → NSH (tilt) → disk collapse + symmetric burst (kilonova-like but ~10³ fainter).

- **Lubow 1992 mode coupling** (λ_i ≈ 0.02 λ_e) naturally predicts the delay — tilt grows at ~2% of eccentricity rate
- **Murray & Armitage 1998** found no evidence this instability grows in CV fluid discs — BUT their simulation used α ≈ 0.1 (high-state), and the instability might work differently at other parameters
- **Doğan+2015 is the leading candidate for the collapse mechanism**: With q=0.3 and disc reaching 0.46a, R_break ≈ 0.35a falls inside the disc. The θ=60° case shows eccentricity-driven enhanced dissipation → disc collapse without full tearing.
- **The symmetric burst** suggests isotropic energy release from the dissipation event
- **See `references/dogan2015-j0727-physical-argument.md`** for the complete physical argument chain

### Summary: Which Paper Explains What?

| Observation | Best Explanation | Confidence |
|-------------|-----------------|------------|
| Eccentric disc (PSH) | 3:1 resonance (Lubow 1991, Whitehurst 1988) | Established |
| Delay between PSH and NSH | λ_i ≈ 0.02 λ_e (Lubow 1992) | Reasonable |
| Tilt onset | Lubow 1992 mode coupling OR other mechanism | Uncertain (Murray+1998 challenges it) |
| Disc collapse | Doğan+2015 eccentricity-driven enhanced dissipation | Viable (new argument with q=0.3) |
| Symmetric burst | Shock-heated material from dissipation | Speculative |

### CV Disc Parameter Context (for tearing applicability)

Nova-like high-state CVs: α ≈ 0.1–0.3, H/R ≈ 0.02–0.05 → **diffusive regime** (α > H/R).
This means warps propagate diffusively, NOT as waves. Held & Ogilvie 2025 studies the wave-like regime (α < H/R) and its results do not directly apply to standard CV discs.

**However, for q = 0.3 with disc reaching 3:1 resonance at ~0.46a** (enabled by high α in VY Scl high state):
- R_break ≈ 0.35a (Doğan eq. 8, θ=45°) < R_disc ≈ 0.46a → **tearing is viable**
- Even without full tearing, eccentricity-driven enhanced dissipation (Doğan θ=60° case) can produce disc collapse
- See `references/dogan2015-j0727-physical-argument.md` for full argument

See `references/cv-disc-parameters.md` for full parameter table with citations.
See `references/3to1-resonance-and-q03.md` for 3:1 resonance radius and q constraint analysis.

## Counter-Evidence: Tilt Usually Enhances Accretion (But Not Always)

Most observed/modelled tilted disks show **enhanced** accretion, not collapse:

- **V603 Aql (Suleimanov+2004)**: NSH state 0.2–0.3 mag BRIGHTER — tilt enhances inner disk accretion. OPPOSITE of J0727.
- **Kimura thesis**: "More gas flows into the inner region of the disk if the tilt angle is higher" (line 7814). Highly tilted disks show alternating oscillations and brightening.
- **Sun+2023 (SDSS J0812)**: Tilted disk → stream crashes into inner disk → enhanced accretion.

**J0727's collapse + symmetric burst accompanying NSH onset is anomalous** — it does not match the standard "tilt → enhanced accretion" picture. However, Doğan+2015's θ=60° case shows that eccentricity-driven enhanced dissipation can produce disc collapse, which is a different pathway from the standard stream-impact picture. See `references/dogan2015-j0727-physical-argument.md`.
