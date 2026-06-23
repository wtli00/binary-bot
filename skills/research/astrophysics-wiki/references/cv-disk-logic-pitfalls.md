# Recurring Logic Pitfalls in CV Accretion Disk Paragraphs

Checklist for polishing and logic-checking CV disk paragraphs — applicable to all paper sections (Discussion, Introduction, Abstract, and Conclusion). Apply these BEFORE finalizing any section that makes claims about CV disk physics. When writing a Conclusion, run through every pitfall explicitly; common conclusion-specific traps include overstating what a cited theory predicted (Pitfall 2) and presenting unequal alternatives as equivalent (Pitfall 4).

---

## 1. TTI/DIM Framework in Novalike Context — Distinguish Misapplication from Deliberate Extension

**The real error:** Citing Osaki (1996, PASP 108, 39) or Lasota (2001, NewAR) as *unqualified support* for thermal-viscous limit-cycle behavior in a **persistent high-state** novalike/VY Scl system — without acknowledging that the standard TTI/DIM framework was designed for dwarf nova outburst cycles and does not directly apply to disks that are persistently in the hot, ionized state.

**Why the standard DIM doesn't directly apply:** The TTI and DIM describe the **dwarf nova outburst cycle** — a thermal-viscous limit cycle in which the disk alternates between quiescence (cold, neutral) and outburst (hot, ionized). TTI adds the 3:1 resonance as a superoutburst trigger for SU UMa stars. A persistently high-state disk never leaves the hot branch of the S-curve, so the standard limit-cycle dynamics don't operate.

**When it's NOT an error — deliberate theoretical extension:** An author may deliberately extend TTI/DIM *concepts* (the S-curve, the mass-accretion vs. tidal-torque balance, the mass-accumulation timescale formalism) to novalike systems as a **novel theoretical framework**. This is a legitimate move — the S-curve and stability criteria are general thermodynamics, not exclusive to dwarf novae. When this is the paper's core argument, flagging it as "TTI misapplied" is wrong.

**Key distinction — before flagging, check:**
- Is the author UNKNOWINGLY treating the system as a DN cycle? → flag as error
- Is the author KNOWINGLY borrowing TTI/DIM machinery to build a new model for novalikes? → don't flag; instead note "relies on extending TTI framework beyond its original domain — requires justification"

**Fix (for genuine misapplication):** Specify which component of the TTI formalism is being used (e.g., "the tidal-dissipation channel discussed in Osaki 1996"). If the system is in persistent high state, the natural framework is steady-state α-disk theory, not TTI/DIM limit-cycle dynamics.

**Example from 2026-05-28 session (deliberate extension, NOT an error):**
> The paper deliberately extends TTI's S-curve and mass-accumulation formalism to novalikes — this is the paper's core argument, not a citation mistake.
> → Do NOT flag as TTI misapplied. Instead note: "novel extension of TTI framework to persistent high-state disks; requires explicit justification."

**Example from 2026-05-28 session (genuine misapplication):**
> "After been eccentric, the AM input...progressively J_d increase and prolonged enhanced tidal dissipation over several hundred days [Osaki+1996+TTI, Osaki+2005+DIM+review]"
> → TTI/DIM references presented as if they directly describe a persistent eccentric high-state disk → flag as misapplied.

---

## 2. Observational Timescale Conflated with Theoretical Prediction

**The error:** Presenting an observed timescale (e.g., "~700 days" delay between PSH and NSH in J0727) as if a specific theory predicted it.

**Why it's wrong:** Lubow (1992, ApJ 398, 525) gives λ_i ≈ 0.02 λ_e — tilt grows ~50× slower than eccentricity. This ratio is dimensionless and independent of absolute timescale. The absolute delay depends on system parameters (q, ring width W, etc.) and is not a prediction of the theory. Citing "~700 days" as if it comes from Lubow 1992 conflates observation with prediction.

**Fix:** Separate the observation ("J0727 shows a ~700 day delay") from the theory ("Lubow 1992's λ_i/λ_e ≈ 0.02 naturally produces a delayed tilt onset"). Never write "Lubow 1992 predicts ~700 days" or equivalent.

**Check pattern:** Any sentence with "[citation] + [specific numerical timescale]" → verify the timescale is actually in the cited paper.

---

## 3. "Transition" vs. "Coexistence/Co-evolution" of PSH and NSH — Nuances

Suleimanov+2024 (A&A 690, A358) contains multiple findings about PSH and NSH in TT Ari that are sometimes conflated:

**Finding A — Coexistence (line 273):**
> "both the apsidal and the nodal precessions were found simultaneously"

PSH and NSH (both precession modes) are detected simultaneously — the disk can be both eccentric AND tilted at the same time. This is coexistence.

**Finding B — Co-evolution with radius (line 1069):**
> "both an increase in the tilted angle of the disk and an increase in ε⁻ are associated with an increase in the outer radius of the disk"

ε₊ and ε⁻ both increase as the disk grows — this is co-evolution with radius.

**Finding C — PSH→NSH transition correlates with brightness, which the authors link to radius:**
> "the transition from the positive to negative superhumps in TT Ari has been associated with a brightness increase, which can also be related to an increase in the outer disk radius"

Suleimanov+2024 themselves connect the PSH→NSH transition to radius increase (via brightness). So saying "PSH-to-NSH transition occurs at larger disk radius" is NOT an error — the paper makes this link explicitly. However, note the chain: transition ↔ brightness ↔ radius, not transition ↔ radius directly.

**TT Ari's brightness-correlated switching (Stanishev+2001, Belova+2013):** fainter state (V > 11.3) → PSH dominant; brighter state → NSH dominant. This is compatible with the radius link if brighter = larger disk.

**Pitfall updated (2026-06-01):** Originally claimed radius-correlated transition was "wrong" and that Suleimanov+2024 only showed coexistence/co-evolution. The paper itself links transition to radius. The correct framing: PSH and NSH can coexist (both precessions simultaneously active), their amplitudes co-evolve with radius, AND the dominance switching from PSH to NSH correlates with brightness/radius. All three statements are consistent.

**Fix when editing:** "PSH-to-NSH transition at a critical outer disk radius" → drop "critical" (the paper doesn't identify a specific threshold radius). Use "the PSH-to-NSH transition, associated with brightness increase and outer disk growth (Suleimanov+2024)". Avoid implying a single deterministic radius threshold.

---

## 4. Lift vs. Mode-Coupling — Frame with Preference, Not Dismissal

**The error:** Listing Montgomery & Martin (2010) lift mechanism alongside Lubow (1992) mode-coupling as undifferentiated equals, without expressing the author's preference or distinguishing observational results from theoretical mechanisms.

**What the user has said (2026-06-15 session):** The user considers both lift and mode-coupling viable mechanisms, with a preference for mode-coupling as "more natural" for J0727. Lift is placed in scare quotes ("lift") to signal skepticism, but is NOT dismissed. The user explicitly rejected an editorial caveat ("though its assumptions have not been independently verified") as lacking basis.

**Correct framing when polishing user's text:**
- List both mechanisms, express preference clearly (e.g., "we favor mode coupling")
- Keep lift in quotes if the user does — it signals the user's stance
- Do NOT add uncited editorial judgments about either mechanism's validity
- When a third item is an observational result (e.g., Suleimanov+2024 "transition radius"), frame it as evidence, not as a competing mechanism

**Fix when editing:** "Tilt may arise from mode coupling (Lubow 1992) or an aerodynamic 'lift' force (Montgomery & Martin 2010); we favor mode coupling." Do not inject qualifiers the user didn't write.

---

## 5. Undefined Phase/Tier Labels

**The error:** Using terms like "stage B", "phase I", or "tier 3" without defining them in the surrounding text.

**Fix:** Either define the label explicitly at first use, or replace with a descriptive phrase (e.g., "the initial disk expansion phase" instead of "stage B").

---

## 6. Reifying Speculative Mechanisms in Cycle Descriptions

**The error:** When writing a proposed evolutionary cycle (e.g., the tilt-disruption cycle), inserting a speculative physical mechanism as a factual step in the sequence — e.g., "long-lived pSHs enable mode coupling, triggering disk tilt."

**Why it's wrong:** The cycle is a proposed framework, not established theory. The chain "pSHs → mode coupling → tilt" is a hypothesis. Even when the paper elsewhere argues for mode coupling as the preferred mechanism, the cycle description itself should distinguish what was observed from what is inferred. Blurring this line in the cycle's summary description weakens the paper's epistemic hygiene.

**Fix:** Use purely observational or temporal language for the cycle steps themselves: "long-lived pSHs and the steadily expanding radius are then followed by the emergence of disk tilt." This describes the observed sequence without committing to a specific mechanism within the cycle narrative. The mechanism discussion belongs in a separate paragraph where uncertainty is properly contextualized.

**Check pattern:** Any sentence in a cycle/sequence description containing "[physical mechanism], [triggering/causing/enabling] [phenomenon]" when the mechanism is speculative → replace with temporal/observational language.

**Example from 2026-06-15 session:**
> Original edit: "...long-lived pSHs and the steadily expanding radius then enable mode coupling, triggering disk tilt"
> User correction: "不能确定是mode coupling，应该更谨慎一点"
> Fix: "...long-lived pSHs and the steadily expanding radius are then followed by the emergence of disk tilt"
