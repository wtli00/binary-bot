# Nova Spectral Evolution and Ejection Physics

Reference for answering questions about nova spectral phases, ejection mechanisms,
and the physics that distinguishes fast vs. slow novae.

Key papers:
- McLaughlin (1944, 1947), Payne-Gaposchkin (1957) — historical 5-system classification
- Williams (1992, AJ, 104, 725) — Fe II vs. He/N spectral classes
- Aydi+2020b (ApJ, 905, 62, arXiv:2010.07481) — 12 novae, all show same 2-flow evolution
- Aydi+2024 (MNRAS, 527, 9303, arXiv:2309.07097) — FeII/HeN are evolutionary phases
- Sokolovsky+2026 (arXiv:2606.12532) — PGIR22akgylf TESS modulation
- Aydi+2026 (Nat Astron, 10, 271) — CHARA imaging of V1674 Her + V1405 Cas

---

## 1. The Four Spectral Phases (Aydi+2024)

All novae, regardless of speed class, go through:

```
Early He/N (Phase 1) → Fe II (Phase 2) → Late He/N (Phase 3) → Nebular
```

### Phase 1: Early He/N
- **When**: early rise to visible peak
- **Spectrum**: P Cygni profiles of Balmer, He I, N II, N III
- **Velocities**: slow (~few hundred km/s)
- **Physics**: ejecta are **optically thick, hot, dense**. High T → He(exc ~20 eV) and N populated. P Cygni = expanding slow flow.
- **PGIR22akgylf**: DBSP spectrum at t0+10d shows He I, N II, Balmer P Cyg → Phase 1 (Sokolovsky+2026 §2.3)

### Phase 2: Fe II
- **When**: near visible peak, late rise to early decline
- **Spectrum**: P Cygni or emission of Fe II (multiplets 42, 48, 49) + O I. He/N lines weaken.
- **Physics**: slow flow cools adiabatically → Fe II recombination becomes dominant coolant ("iron curtain"). Ejecta still optically thick enough for P Cygni.
- **Fe II as coolant**: thousands of low-excitation transitions; collision/ionization energy efficiently radiated via Fe II at any temperature.

### Phase 3: Late He/N
- **When**: decline from peak
- **Spectrum**: **emission** lines (not P Cygni) of He I, He II, N II, N III. Fe II disappears.
- **Physics**: ejecta density drops → **optically thin**. P Cyg absorption vanishes. He II (IP ~54 eV) appears → hot WD UV/X-ray irradiation penetrates. Fe II cooling ineffective at low density (low collision rate).
- **Corresponds to McLaughlin's diffuse-enhanced + Orion systems**.

### Nebular Phase
- Forbidden lines: [O III] 4959/5007, [N II] 5755, [O II] 7320/7330, high-ionization Fe.
- n_e ≲ 10⁶ cm⁻³ → metastable decays permitted.
- Coincides with SSS (super-soft source) emergence — nuclear-burning WD directly visible.

### Duration difference by speed class
- Fast novae (t2 ~ days): Phase 1–2 last hours to 1–2 days → usually first caught in Phase 3
- Slow novae (t2 ~ months): Phase 1–2 last days to weeks → "Fe II novae" are just slow novae caught in Phase 2

→ This resolves Williams vs. Shore debate: Fe II and He/N are **evolutionary phases, not intrinsic classes.**

---

## 2. The Multiple-Outflow Picture (Aydi+2020b)

**All 12 novae show the same spectral evolution:**

1. **Before peak**: slow P Cygni (v_abs ~ −200 to −1000 km/s). This is the **slow flow** — initial ejection/expansion, concentrated toward orbital plane.
2. **After peak**: fast broad emission emerges (FWZI > 1000 km/s, often 2× slow velocity) **while** slow P Cygni remains superimposed. The fast flow is **inside** the slow flow (geometry: slow-outside, fast-inside).
3. **Intermediate component** (3rd velocity system): appears when fast catches up with slow → swept-up shell. Timing coincides with optical peak and GeV γ-ray onset.

### Physical interpretation
- **Slow flow**: initial envelope expansion (impulsive + CE-assisted). Carries ~80-90% of mass (Shen & Quataert 2022).
- **Fast flow**: radiation-driven wind from continuing nuclear burning. Lower density, propagates freely in polar directions (slow flow concentrated in orbital plane → oblate geometry).
- **Collision**: fast slams into slow → shocks → GeV γ-rays + hard X-rays + optical contribution.

---

## 3. The Three Ejection Mechanisms

| Mechanism | Driver | Condition | Effectiveness |
|-----------|--------|-----------|---------------|
| Impulsive ejection | TNR explosion + β-decay heating | **Degenerate** envelope base → thermostat broken | Dominant in massive WDs |
| Radiation-driven wind | Near-Eddington nuclear burning, Fe opacity bump | Nuclear burning continues; needs massive WD (≳0.8 M⊙) for **unbound** wind | Partial, mass-dependent |
| CE interaction | Companion orbital energy transfer | Envelope expands to engulf companion | Critical for low-mass WDs |

### Why degenerate vs. non-degenerate matters
- **Degenerate** (massive WD, high g): P ∝ ρ⁵/³, independent of T → heating doesn't expand → thermostat broken → runaway → impulsive ejection
- **Non-degenerate** (low-mass WD): P ∝ ρT → heating → expansion → cooling → **stable, gradual burning**
- Non-degenerate → no impulsive ejection → slow rise → must rely on wind + CE to expel envelope

### Fast vs. slow nova physics
- **Fast nova** (massive WD, degenerate): impulsive + wind sufficient for ejection. CE optional.
- **Slow nova** (low-mass WD, non-degenerate, dwarf companion): impulsive absent, wind insufficient → **CE must fill the gap**
- **Symbiotic slow eruption** (low-mass WD, non-degenerate, **giant** companion): impulsive absent, wind insufficient, **CE impossible** (companion too far) → **decades-long eruption** (Z And type)

---

## 4. Common-Envelope: Configuration vs. Interaction

### Important distinction

| Term | Meaning | Evidence strength |
|------|---------|-------------------|
| CE **configuration** | Envelope physically engulfs both stars. Geometrical fact. | Direct: CHARA measures ~0.85 AU radius at t0+53 (Aydi+2026) |
| CE **interaction** | Orbital energy transferred to envelope, assisting ejection. Physical process. | **Inferred**: consistent with Shen & Quataert framework but no direct measurement of orbital energy transfer |

### Aydi+2026 CHARA evidence for V1405 Cas
- Epochs 1–2 (t0+53,55): compact central source, R ≈ 0.85 AU, >95% of flux → envelope still bound, engulfing binary
- If impulsively ejected at t0 with observed v~700–1500 km/s → expected 23–46 AU → observed 25–50× smaller
- Epoch 3 (t0+67): central source drops to ~45% of flux → envelope ejected between d55–67
- GeV γ-rays detected t0+64–76 → shocks from delayed ejection

### What is NOT directly measured
- Orbital period change (ΔP/P)
- Energy transferred from orbit to envelope
- Whether the 0.1802 d modulation in PGIR22akgylf truly traces orbital period

---

## 5. PGIR22akgylf: Key Physics Connections

- P = 0.1802 d modulation detected in TESS Sector 55 (t0+3 to t0+16)
- Modulated light: photosphere comparable to binary separation (R_ph ~10–25 R⊙ vs. a ~1.5–2.5 R⊙)
- Modulation absent in Sector 74/75 (t0+505): envelope dispersed
- 4% period difference from ground-based I-band (Schmidt 2022): explained by Fabian & Pringle (1977) wind pattern evolution — **observed period ≠ orbital period** when measuring scattering surface in expanding wind
- Can't be real ΔP_orb: would require ΔM ~ 10⁻² M⊙ — orders of magnitude above available envelope mass
- The slow-nova classification: not symbiotic → must have dwarf donor (P_orb hours, not years)

---

## 6. Key Terminology

- **nova shell** = the ejected **material** (physical entity, has mass, inertia)
- **photosphere** = τ~1 surface (optical definition, depends on density and opacity)
- After peak: photosphere detaches from shell and shrinks inward while shell continues outward
- **WD atmosphere** = pre-eruption accreted H layer (same material, pre-expansion)
- **Nova envelope** = post-TNR expanding but still possibly bound material
- **Nova shell/ejecta** = post-ejection, unbound, freely expanding

The same mass evolves: WD atmosphere → nova envelope → nova shell.

---

## 7. Common Pitfalls

- **Don't confuse CE configuration with CE interaction.** One is geometry, the other is energy transfer.
- **Don't assume "observed period = orbital period"** in nova envelopes — Fabian & Pringle (1977) spiral wind pattern produces drifting periods.
- **Fe II vs. He/N is temporal, not intrinsic.** Classifying a nova as "Fe II type" just means it was first observed in Phase 2.
- **Non-degenerate envelope → no impulsive ejection → slow rise.** The missing piece is NOT the fuel or CNO cycle — it's the broken thermostat (degeneracy → P independent of T → runaway).
- **DOI → arXiv mapping is unreliable.** When fetching papers from DOI alone, arXiv often maps to wrong papers (e.g., for Aydi+2020b, DOI 10.3847/1538-4357/abc3bb mapped to Emotion Carrier Recognition). Always verify by using arXiv API search (`export.arxiv.org/api/query?search_query=...`) with author names + publication year + journal, rather than relying on DOI-resolved arXiv IDs.