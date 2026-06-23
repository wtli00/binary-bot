# Tearing Terminology Ambiguity in Astrophysics Literature

"Disc tearing" is used with at least three distinct physical mechanisms in the literature. When encountering "tear", "tear up", "breaking", or "tearing" in a paper, **always determine which mechanism is meant** before drawing conclusions.

## Mechanism 1: Differential Precession Tearing (Nixon et al.)

**Papers**: Nixon, King & Price 2013 (MNRAS 434, 1946); Doğan et al. 2015 (MNRAS 449, 1251); Nixon & King 2012 (MNRAS 421, 1201)

**Physics**: External torque (Lense-Thirring, companion tidal) induces differential precession. When precession torque > viscous communication torque → disc breaks into independent rings that precess separately.

**Key criterion**: G_p ≳ G_ν → R_break ∝ (α / |sin2θ|)^{1/3} (H/R)^{1/3} a

**Signature**: Disc splits into discrete rings at well-defined radii; rings precess independently; angular momentum cancellation between counter-rotating orbits → enhanced accretion

## Mechanism 2: Thermal-Viscous Gap Formation (Kimura)

**Source**: Kimura thesis §5.6.3 (lines 8246–8272): "This is because a vacuum region appeared around r_input,min, which tried to tear up the disk."

**Physics**: In a tilted disc, the gas stream deposits mass at specific radii (between r_input,min and Lubow-Shu radius). When the inner disc drops to the cool state, viscosity becomes very low. The region receiving stream input has higher specific angular momentum (h_LS) than the local disc material. The angular momentum source term (h − h_LS)s in Eq.(5.8) becomes negative → material flows outward → vacuum region forms near r_input,min → disc "tears" (splits into inner cool disc + outer disc with boundary near r_LS).

**Key equation**: Ṁ ∂h/∂r = ∂/∂r (2πr²W) + D + (h − h_LS)s [Kimura Eq.5.8]

**Signature**: Gap forms at r_LS; NOT driven by precession; requires tilted disc geometry + thermal-viscous instability; numerical difficulty (simulation crashes) rather than clean physical breaking

**Critical distinction**: This is a **thermal-viscous instability** effect, NOT a tidal/precession effect. The word "tear" here is colloquial — Kimura is describing a numerical simulation failure, not claiming physical disc tearing in the Nixon sense.

## Mechanism 3: Warp-Induced Breaking (Held & Ogilvie)

**Source**: Held & Ogilvie 2025/2026 (MNRAS, doi:10.1093/mnras/stag245)

**Physics**: Large-amplitude warps (ψ_max ≳ 1) in the wave-like regime (α < H/r) produce supersonic horizontal sloshing motions. Converging shocks form → enhanced dissipation → gap opening → disc breaks into rings.

**Key criterion**: ψ_max ≳ 1 (for warp wavelength λ ~ 90H₀)

**Signature**: ~4 rings separated by gaps ~10H₀; breaking from warp peaks; shocks as dissipation source; operates in wave-like regime only

**Critical distinction**: This mechanism requires α < H/r (wave-like regime). Standard nova-like CV discs are in the diffusive regime (α > H/R), so this mechanism does NOT directly apply to CVs.

## How to Determine Which Mechanism

1. **Check what drives the precession/torque**: Lense-Thirring (BH spin) or companion tidal → Mechanism 1. Stream mass input + low viscosity → Mechanism 2. Self-consistent warp evolution → Mechanism 3.

2. **Check the regime**: α > H/r → diffusive (Mechanisms 1 or 2). α < H/r → wave-like (Mechanism 3 possible).

3. **Check the result**: Independent precessing rings → Mechanism 1 or 3. Gap at specific radius (r_LS) without independent precession → Mechanism 2.

4. **Check the context**: Paper by Nixon/King/Price group → almost always Mechanism 1. Kimura thesis → Mechanism 2. Held/Ogilvie → Mechanism 3.

## Application to J0727

J0727 timeline: PSH (eccentricity) → hundreds of days delay → NSH (tilt) → disk collapse + symmetric burst.

**Mechanism 1 (Doğan+2015) is the leading candidate for the collapse**, with an important caveat:

For q = 0.3 with disc reaching the 3:1 resonance at ~0.46a (enabled by high α ≈ 0.1–0.2 in VY Scl high state), the breaking radius R_break ≈ 0.35a falls INSIDE the disc → tearing is viable. Even without full tearing, the θ=60° case shows eccentricity-driven enhanced dissipation (inner-outer disc interaction at pericentre) → disc collapse without clean ring formation.

- Mechanism 2: Would produce gap formation at r_LS; not the same as global collapse
- Mechanism 3: Requires wave-like regime (α < H/r), not applicable to standard CV discs

See `references/dogan2015-j0727-physical-argument.md` for the complete argument chain.
