# Angular Momentum in the Circular-to-Eccentric Disk Transition

> Condensed reference on how disk angular momentum changes during the eccentricity instability.
> Part of the CV accretion disk dynamics knowledge bank.

## Core Result

**The circular disk has MORE angular momentum than the eccentric disk.** After the eccentricity instability develops, the disk settles into a new equilibrium with lower mass and lower angular momentum.

## Physical Mechanism

At fixed Ṁ, the disk reaches a balance between angular momentum input (from L1) and removal (tidal torques). When eccentricity develops, tidal torques become much more efficient at removing angular momentum. The new equilibrium has less stored angular momentum — the disk becomes more compact.

Analogy: same inflow rate, wider drain pipe → lower steady-state water level.

## Key Evidence (with original quotes)

### Smith+2007 (3D SPH, MNRAS 378, 785)

> "initially the disc mass builds, exponentially approaching a steady-state value. Then as eccentricity increases, **the disc mass tends to a new lower steady state value**. This reveals the non-eccentric accretion disc approaching an equilibrium between the tidal removal of angular momentum and the angular momentum added by material from the L1 point. As the disc becomes eccentric it readjusts to a new equilibrium in which tidal removal of angular momentum is more efficient. This is exactly the premise of the TTI model."

Quantitative: ~4% increase in viscous torque between circular and eccentric disk (depends on q).

> "With the assumption of a radial dependence of viscosity, we deduce an effective **~4 per cent increase viscous torque** between a disc which is circular and one that is eccentric. The increase depends on q."

Physical carrier of angular momentum transport — spiral density waves:

> "Very clear too in the surface density maps are tightly wrapped spiral density waves which extend from the outermost regions to small radii. They produce shear and dissipation in the outer disc, and propagate angular momentum outwards, allowing disc gas to move inward."

### Murray+1998 (2D SPH, MNRAS 297, 323)

> "Should the disc encounter the 3:1 eccentric inner Lindblad resonance and become tidally unstable, then **tidal torques become much more efficient at removing angular momentum from the disc**. The disc then shrinks and Ṁ_d increases. The resulting increase in disc luminosity is found to be consistent with the excess luminosity of a superoutburst."

### Osaki+2013 (PASJ 65, 50 — TTI model review)

> "Smith et al. (2007) made 3D SPH simulations of superhumps, and found such enhanced tidal torques as to **transfer the angular momentum from the disk to the binary's orbital motion** when the eccentric instability develops, as suggested in the TTI model."

> "The eccentric disk eventually returns to a circular one because of the **addition of matter of low specific angular momentum**. Because of the enhanced tidal torque during the superoutburst stage, **the disk becomes compact in the end**."

### Lubow+1991 (ApJ 381, 259 — analytical)

Eccentric Lindblad resonance directly couples disk angular momentum to tidal potential:

> "mechanical energy changes Ė due to an eccentric Lindblad resonance for potential Φ_m are related to angular momentum changes Ṡ by Ė = Ω_e Ṡ"

## Complete Angular Momentum Cycle

```
Circular disk equilibrium (AM input ≈ tidal removal, disk stores relatively more AM)
    ↓ Disk expands / accumulates mass
Reaches 3:1 resonance → eccentricity instability triggered
    ↓
Eccentricity grows → tidal torques increase sharply (~4%+)
    ↓
AM removal accelerates → disk shrinks, AM decreases, Ṁ_d increases
    ↓
Low-specific-AM matter added → eccentricity decays → returns to circular
    ↓
New cycle begins
```

## Caveats

- The ~4% torque increase is from Smith+2007's 3D SPH for q = 0.05–0.17; exact value depends on q
- This applies to the SU UMa superoutburst cycle; VY Scl high-state behavior may differ (Ṁ persistently high, disk may stay near eccentric state longer)
- "Angular momentum decrease" refers to AM stored IN THE DISK, not total system AM — the AM is transferred to the companion's orbit
