# Disk Tilt → Collapse: Literature Search Results

**Date**: 2026-05-27
**Question**: What evidence supports the hypothesis that disk tilt causes disk collapse?
**Conclusion**: **No direct evidence found** in the wiki (212 papers) or web search. This may be a novel phenomenon.

## Search Strategy

### Wiki search
Searched `/Users/li/AI/CV/wiki/` using patterns:
- `tilt.*collapse`, `collapse.*tilt`, `tilted.*disk.*collapse`
- `warped.*accretion.*rate`, `tilt.*accretion.*enhance`
- `Kozai.*Lidov.*CV`, `Kozai.*cataclysmic`
- `tilt.*destab`, `inclined.*disk.*unstable`
- `boundary layer.*tilt`, `tilted.*inner.*disk`
- `NSH.*accretion.*rate.*increase`, `tilted.*brightening`

### Web search (arXiv, Semantic Scholar)
- arXiv: "tilted disk" "accretion" "collapse" → 1 result (Kerr-Taub-NUT BH, irrelevant)
- arXiv: "tilted disk" "enhanced accretion" → 0 results
- arXiv: "tilted accretion disc" instability accretion → 2 results (see below)
- arXiv: "disc tearing" accretion binary → 4 results (see below)
- arXiv: "warped disc" "accretion rate" → 3 results (see below)
- Semantic Scholar: tilted accretion disk instability binary outburst → 179 results, top relevant ones below

## Findings by Category

### A. Tilt → Enhanced Accretion (OPPOSITE of collapse)

1. **Kimura thesis (Observational and Theoretical Studies on Dwarf-nova Outbursts)**
   - Highly tilted disks: "More gas flows into the inner region of the disk if the tilt angle is higher, and hence, the outbursts are easily triggered at the inner disk" (line 7814)
   - Highly tilted disk "experiences alternately oscillations and brightening" (line 7810)
   - Inner disk stays in hot state; cooling waves propagate inward but get interrupted at inner hot/cool boundary
   - Cooling wave occasionally reaches innermost region → luminosity dip (line 7859)
   - **Relevance**: Closest to a "collapse" mechanism — if cooling wave penetrates to inner disk, entire disk could switch to cool state. But Kimura models this as a repeating cycle, not one-time collapse.

2. **V603 Aql (Suleimanov+2004)**
   - NSH state is 0.2–0.3 mag BRIGHTER than PSH state
   - Explained by larger disk + tilt enhancing inner disk accretion
   - **OPPOSITE of J0727**: V603 Aql NSH = high-Ṁ state; J0727 NSH = collapse state

3. **Sun+2023 (SDSS J0812)**
   - "if the disk is tilted, the stream can easily crash into the inner disk" (line 60)
   - Stream normally hits bright spot on rim; tilt redirects it inward
   - Could trigger structural reorganization but not documented as "collapse"

### B. Tilt → Disk Disruption/Tearing

4. **Doğan+2015 (θ=60°)**
   - Kozai-Lidov mechanism in fluid disc (first confirmed)
   - Antiphase oscillations in inclination and eccentricity
   - Accretion rate varies by ~3 orders of magnitude
   - **But**: timescale is binary orbital period, not hundreds of days

5. **Larwood+1996 (𝒜 ≳ 30)**
   - Thin discs disrupted by differential precession
   - "the sound speed is too low to allow efficient communication between constituent parts of the disc" (line 38)
   - **Requires extremely thin disc** (𝒜 ~ 50)

### C. Tilt Growth Rate (explains delay, not collapse)

6. **Lubow 1992 (ApJ 398, 525)**
   - λ_i = 0.02 λ_e at 3:1 resonance (line 476)
   - Tilt grows at ~2% of eccentricity rate → naturally explains hundreds of days delay
   - Does NOT predict what happens when tilt reaches critical amplitude

### D. Tilt → Structural Changes (indirect)

7. **Montgomery+2012**
   - Naturally tilted disk has non-uniform thickness
   - "the outermost disk annulus is geometrically thin, whereas the next two adjacent inner annuli are thicker"
   - "The coldest particles sink toward the disk midplane, forming a thin, cold, dense, tilted midplane" (line 48)
   - Structural reorganization could trigger thermal instability

8. **Nixon+2013 (angular momentum cancellation)**
   - 45° < θ < 135°: counter-rotating rings cancel angular momentum → dynamical infall
   - Geometric proof: l · l' = cos(2θ), need 2θ > 90°
   - **But**: applies to circumbinary disc tearing, not CV circumprimary

### E. Web Search Results: Disc Tearing → State Transitions (NEW from 2026-05-27 web search)

9. **Nixon & Salvesen 2013 (MNRAS 437, 3994)** — "A physical model for state transitions in black hole X-ray binaries"
   - Proposes disc tearing (Lense-Thirring) as explanation for X-ray binary state transitions
   - When LT precession > local disc viscosity → disc breaks into rings → dynamic accretion flow
   - Discusses implications for QPOs and disc-jet-corona coupling
   - **Relevance**: State transition mechanism via disc tearing. But LT effect requires spinning BH → not applicable to CV white dwarfs.

10. **Raj & Nixon 2021 (ApJ 909, 81)** — "Disc tearing: implications for black hole accretion and AGN variability"
    - Warp instability near inner edge → quasi-periodic eruptions (QPE) in GSN 069, RX J1301.9+2747
    - Warp instability at larger radii → accretion rate varies on changing-look AGN timescales
    - "some of the variability properties of accreting black hole systems may be explained by the disc being significantly warped, leading to disc tearing"
    - **Relevance**: Tilt/warp → tearing → accretion variability. Analogous physics but AGN scale.

11. **Held & Ogilvie 2025/2026 (MNRAS, doi:10.1093/mnras/stag245)** — "Disc breaking and parametric instability in warped accretion discs"
    - Wiki entry: `raw/papers/Held+Ogilvie+2025+disc_breaking_warped.md`
    - First local (shearing box) simulations of disc breaking in warped disc
    - ψ_max ≳ 1 → disc breaks into ~4 rings on ~20 orbit timescale, gaps ~10H
    - Mechanism: shocks from warp steepening → enhanced dissipation → gap opening
    - ψ_max ≲ 1 → parametric instability (no breaking), warp propagates as bending wave
    - **Relevance**: Establishes the microphysics of HOW warps lead to breaking. Wave-like regime (α < H/R).

12. **Murray & Armitage 1998 (MNRAS 300, 561–571)** — "Tilted accretion discs in cataclysmic variables: tidal instabilities and superhumps"
    - 3D SPH simulations of tidal instabilities in CV accretion discs
    - Confirms eccentric instability at 3:1 resonance → positive superhumps
    - **BUT**: "we find no evidence that the companion gravitational tilt instability can grow fast enough in a fluid disc to create a measurable inclination"
    - **Relevance**: Challenges whether Lubow 1992 tilt instability actually operates in CV fluid discs. The tilt may need to come from a different mechanism (stream-disk impact, radiation, magnetic) rather than tidal mode coupling.

### F. Additional CV-Related (from web search)

13. **Castro Segura et al. 2020 (MNRAS 498)** — "Bow-shocks, nova shells, disc winds and tilted discs: The Nova-Like V341 Ara Has It All"
    - Nova-like V341 Ara shows evidence for tilted disc alongside other phenomena
    - Not directly about tilt → collapse

## Key Tension

Most literature associates disk tilt with **enhanced accretion and brightening** (Kimura, V603 Aql, Sun+2023). J0727 shows the **opposite**: tilt accompanies disk collapse and dimming. This suggests:

1. J0727's collapse may be triggered by tilt reaching a critical threshold that crosses into a different physical regime (not captured by existing models)
2. The symmetric burst (kilonova-like but ~10³ fainter) suggests a geometric/isotropic event, not enhanced accretion
3. The "collapse + burst" may be a **new phenomenon** — or an extreme parameter case of known mechanisms
4. Murray & Armitage 1998 finding that tilt instability doesn't grow fast enough in CV fluid discs raises the question: if Lubow 1992 mode coupling didn't produce the tilt, what DID?

## What Would Constitute Evidence

- SPH simulation showing tilted circumprimary disc undergoing sudden structural collapse when tilt exceeds threshold
- Observational evidence of other CVs showing NSH onset accompanied by dimming/burst
- Analytical model connecting tilt-induced differential precession to thermal-viscous instability threshold
- Evidence for alternative tilt excitation mechanisms in CVs (stream impact, radiation warping) if Lubow 1992 mode coupling is too slow
