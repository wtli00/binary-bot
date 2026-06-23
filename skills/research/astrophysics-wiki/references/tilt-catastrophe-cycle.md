# Tilt-Catastrophe Cycle — A Disk Evolution Framework for VY Scl Stars

## Origin

Proposed in the 2026-06-01 session as an extension of the TTI model from dwarf novae to novalike/VY Scl systems. The key distinction from standard TTI: tilt is the **driver** of the cycle's collapse phase, not just a byproduct of eccentricity.

## Naming

**tilt-catastrophe cycle** (首选). Alternatives considered: tilt-driven disk cycle, tilt-mediated collapse cycle, tilt-instability cycle. Key requirement from the user: the name must include "tilt" as the distinguishing physics (vs. standard TTI tidal limit cycle), because statistical evidence links tilt (NSH) to VY Scl low-state occurrence.

## Four Stages

```
Stage A: Minimal disk → Large circular disk (mass accumulation from donor)
Stage B: Large circular disk → Eccentric disk (3:1 resonance → PSH)
Stage C: Eccentric disk → Tilted eccentric disk (Lubow 1992 mode coupling, λ_i ≈ 0.02 λ_e)
Stage D: Tilted eccentric disk → Collapse → Minimal disk (Doğan+2015 tearing criterion)
```

## Distinction from Standard TTI

| Aspect | Standard TTI (SU UMa) | Tilt-Catastrophe Cycle (VY Scl) |
|--------|----------------------|-------------------------------|
| Thermal state | Alternates hot/cold | Persistently hot (ionized) |
| Ṁ_T | Low, disk mass-limited | High, sustained by donor |
| Tidal cycle | Circular ↔ eccentric (superoutburst) | Circular → eccentric → tilted → collapse |
| Tilt role | None (or incidental) | Central — drives collapse |
| End state | Gradual decay to quiescence | Catastrophic collapse + symmetric burst |
| Key physics | Thermal + tidal instability | Tidal instability + tilt instability + Doğan+2015 tearing |

## Physical Chain

1. Ṁ_T sustained above Ṁ_cr,hot → disk permanently on hot thermal branch → **no thermal outbursts**
2. Disk expands to 3:1 resonance → eccentric instability (Lubow 1991) → PSH
3. Eccentricity enables tilt growth via mode coupling (Lubow 1992, ApJ 398, 525; λ_i ≈ 0.02 λ_e)
4. Once tilt amplitude sufficient + disk large enough → Doğan+2015 tearing criterion met → catastrophic collapse
5. Collapse compacts disk → quasi-circular minimal configuration → Stage A restarts
6. Residual tilt in minimal disk may accelerate subsequent cycles (speculative)

## Observational Support

- J0727: PSH → NSH → collapse sequence with ~700d PSH duration, ~hundreds of days PSH-to-NSH delay
- TT Ari: ε₊ and ε⁻ co-evolve with disk radius (Suleimanov+2024); PSH→NSH transition correlates with brightness/radius
- NL permanent superhumps (Skillman+Patterson 1993, Retter 1997, Boyd+2017, Bruch 2023): evidence for stable eccentric phase
- Statistical link between tilt (NSH) and VY Scl low-state occurrence

## Open Questions

- Can a minimal disk retain coherent tilt? (physical mechanism for "tilt memory" needed)
- Why only one collapse event in J0727 rather than periodic cycles?
- Does Ṁ_T actually exceed tidal extraction rate for NLs? (quantitative verification needed)
- Is Lubow 1992 mode coupling verified for CV fluid disks? (Murray & Armitage 1998 found it does NOT grow at CV parameters)
