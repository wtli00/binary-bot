# Montgomery Framework: Critical Analysis (Session 2026-05-25)

## Four-Paper Narrative Arc

Montgomery constructed a cumulative framework for tilted disk physics:

| Paper | Question | Status |
|-------|----------|--------|
| **2009a** (MNRAS 394, 1897) | If disk IS tilted, where does NSH light come from? | ✅ Solid — inner annuli (~0.1a) via gas stream overflow; 100k SPH, q=0.35–0.55 |
| **2009b** (ApJ 705, 603) | How does tilted disk precess? | ✅ Reasonable — Earth-Moon-Sun tidal torque analogy; analytic ε₋(q,θ) |
| **2010** (ApJ 722, 989) | Why does disk tilt? LIFT FORCE | 🔴 Creative but flawed — category error (airfoil → accretion disk), Bernoulli assumptions violated, free parameters tuned |
| **2012** (ApJL 745, L25) | Can SPH verify lift? | 🔴 Inconclusive — 25k particles, q=0.45, α=0.5, post-hoc reasoning, unreproduced for 12+ yrs |

## Citation Verification: Montgomery 2010 → Lubow & Shu 1975

Montgomery & Martin (2010, §2.3) cite Lubow & Shu (1975) to support their claim of "asymmetrical orientation with respect to the gas stream" creating "an angle of attack between the gas stream and the disk rim."

**What Lubow & Shu 1975 actually established:**
- The L1 gas stream exits at angle θₛ = 19.5°–28.4° from the line of centers IN THE ORBITAL PLANE
- This is Roche lobe overflow geometry — the stream follows the potential valley at L1
- The paper analyzes COPLANAR flow only; no vertical asymmetry is discussed

**The misattribution:**
- Montgomery needs VERTICAL asymmetry (over vs under disk flow) to justify lift
- Lubow & Shu's θₛ is an IN-PLANE angle — stream is deflected sideways, not vertically
- Montgomery conflates in-plane geometry with vertical asymmetry → category error
- This is a critical distinction: orbital-plane geometry ≠ vertical asymmetry

**Key distinction for future analysis:**
- "Stream angle" (θₛ, Lubow & Shu) = in-plane deflection from line of centers
- "Angle of attack" (Montgomery) = vertical angle between stream and disk face — NOT established by Lubow & Shu
- When a paper cites a source for a claim, verify that the source actually supports that claim in that dimension

## PSH↔NSH Transition: Two Different Paths

| System | PSH→NSH Path | NSH State Characteristic |
|--------|-------------|------------------------|
| **J0727** (user's target) | Persistent PSH → P_+ lengthens → PSH vanishes + NSH appears + disk COLLAPSES | Post-collapse low state |
| **V603 Aql** (Suleimanov+2004) | Switches between PSH and NSH states | NSH state is 0.2–0.3 mag BRIGHTER |

**V603 Aql mechanism (Suleimanov+2004):**
- Higher ṁ → larger disk (R_d/a = 0.345→0.40) → outer disk more tilted → NSH dominates
- Tilt increases with disk radius (Fig. 10 model)
- NSH state = HIGH state: larger disk, higher ṁ, brighter

**J0727 mechanism (user's hypothesis):**
- Persistent eccentric disk → gradual expansion → tilt excitation threshold reached
- Tilt → gas stream overflow → enhanced inner disk accretion → rapid mass depletion
- Disk collapse → PSH vanishes, NSH persists (tilt decay slow)
- NSH state = POST-COLLAPSE state: smaller disk, lower ṁ

**Why different paths?** Open question — possibly different q, ṁ absolute values, or initial tilt mechanism. Worth discussing in the paper.
