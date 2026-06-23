# Disk Projection Area Geometry

## Formula

For a flat circular disk of area $A$, when the disk normal $\hat{m}$ makes angle $\alpha$ with the line of sight (plane normal $\hat{n}$):

$$A_{\text{proj}} = A |\cos\alpha|$$

**The absolute value is essential.** When $\cos\alpha < 0$, the disk normal points away from the observer, but we still see the disk (the other face). The projected area is always non-negative.

## Tilted Precessing Disk

If the disk's rotation axis $\hat{k}$ makes angle $i$ with $\hat{n}$, and the disk normal $\hat{m}$ is tilted by $\theta$ from $\hat{k}$, then as the disk spins ($\hat{m}$ precesses around $\hat{k}$):

$$\cos\alpha(t) = \cos\theta\cos i - \sin\theta\sin i\cos(\omega t)$$

Therefore:

$$A_{\text{proj}}(t) = A|\cos\theta\cos i - \sin\theta\sin i\cos(\omega t)|$$

### Limiting cases

| Condition | $\cos\alpha$ | Physical meaning |
|-----------|-------------|------------------|
| $\theta=0$ | $\cos i$ | Normal always along $\hat{k}$, projection constant ✓ |
| $i=0$ | $\cos\theta$ | Rotation axis ∥ line of sight, projection constant ✓ |
| $\phi=0$ | $\cos(\theta+i)$ | Normal furthest from $\hat{n}$, projection minimum ✓ |
| $\phi=\pi$ | $\cos(\theta-i)$ | Normal closest to $\hat{n}$, projection maximum ✓ |

### Edge-on case ($i=90°$)

$$A_{\text{proj}}(t) = A\sin\theta|\cos(\omega t)|$$

- Oscillates between 0 and $A\sin\theta$
- Time average: $\langle A_{\text{proj}} \rangle = A\sin\theta \cdot 2/\pi \approx 0.637 A\sin\theta$
- When $\theta=0$: always 0 (edge-on) ✓
- When $\theta>0$: projected area increases from 0 ✓

**Pitfall**: Without the absolute value, the formula gives negative values and time average = 0 for $i=90°$, which is unphysical.

### Application to Suleimanov+2024 (TT Ari)

Suleimanov+2024 Section 4.2 uses this geometry to explain brightness variations of TT Ari when a tilted disk exists. The light curve is sine-like (single-wave, not double-wave), implying $\theta < i$. The brightness maximum occurs when the disk normal is closest to the line of sight (angle = $i - \theta$), and minimum when furthest (angle = $i + \theta$). The amplitude of brightness variation increases with $\varepsilon^-$ (and hence with disk radius), supporting the idea that larger disk radius → larger tilt angle.

## References

- Suleimanov et al. 2024 (A&A 690, A358): Section 4.2, eq. 15 for tilted disk precession
- Montgomery 2009 (ApJ 705, 603): Tilted disk precession model
