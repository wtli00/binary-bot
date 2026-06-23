#!/usr/bin/env python3
"""Generate Fabian & Pringle (1977) spiral density pattern + scattering surface diagram.

Two-panel figure showing how scattering surface evolution produces a period shift:
  Left: Scattering surface at LARGER radius → pattern rotates slower → longer P_obs
  Right: Scattering surface RETREATED inward → pattern rotates faster → shorter P_obs

Usage: python3 plot_spiral_pattern.py [output_path]
  output_path: output PNG path (default spiral_density_scattering_surface.png)

Requires: numpy, matplotlib
"""

import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

outpath = sys.argv[1] if len(sys.argv) > 1 else '/Users/li/AI/CV/spiral_density_scattering_surface.png'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))

for ax, ss_radius, title, p_label in [
    (ax1, 0.9, 'Early (Sector 55): envelope dense\nScattering surface at LARGER radius → P_obs ≈ P_orb',
     'P_obs ≈ P_orb\n(spiral passes at orbital rate)'),
    (ax2, 0.65, 'Late (ground-based): envelope dispersing\nScattering surface RETREATED → P_obs < P_orb',
     'P_obs < P_orb\n(spiral passes FASTER\nat smaller radius)'),
]:
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect('equal')

    # Binary
    ax.add_patch(Circle((0, 0), 0.08, color='#3366CC', zorder=5))
    ax.add_patch(Circle((0, 0), 0.09, color='white', zorder=4))
    ax.add_patch(Circle((0, 0), 0.08, color='#3366CC', zorder=5))
    ax.annotate('binary\n(WD+donor)', (0, -0.35), fontsize=11, ha='center', color='#3366CC', fontweight='bold')

    # Scattering surface
    ax.add_patch(Circle((0, 0), ss_radius, fill=False, edgecolor='#CC0000', linewidth=3, linestyle='--', zorder=3))
    ax.annotate('scattering\nsurface (τ~1)', (ss_radius + 0.02, -0.15), fontsize=11, color='#CC0000',
                ha='left', fontweight='bold')

    # Spiral density pattern
    theta = np.linspace(0, 6*np.pi, 800)
    r = 0.25 + 0.03 * theta
    x_sp, y_sp = r * np.cos(theta), r * np.sin(theta)
    mask = r <= ss_radius
    ax.plot(x_sp[mask], y_sp[mask], color='#E07000', linewidth=4, alpha=0.8, zorder=2)
    # Faded continuation outside
    ax.plot(x_sp[~mask & (r <= 1.6)], y_sp[~mask & (r <= 1.6)],
            color='#E07000', linewidth=1.5, alpha=0.2, zorder=2)

    # Observer
    ax.annotate('observer', (0, 2.5), fontsize=12, ha='center', fontweight='bold', color='gray')
    ax.annotate('', xy=(0, 1.8), xytext=(0, 2.4),
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

    # Period label
    ax.annotate(p_label, (1.6, 2.0), fontsize=12, ha='center', va='top',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', alpha=0.9), fontweight='bold')

    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.axis('off')

# Retreat arrow on right panel
ax2.annotate('surface\nretreated\ninward', (0.25, 0.75), fontsize=10, color='#CC0000', ha='left', fontweight='bold')
ax2.annotate('', xy=(0, 0.5), xytext=(0, 1.0), arrowprops=dict(arrowstyle='->', color='#CC0000', lw=3))

fig.suptitle('Fabian & Pringle (1977): Spiral Density Pattern + Evolving Scattering Surface → Period Shift',
             fontsize=16, fontweight='bold', y=0.99)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(outpath, dpi=200, bbox_inches='tight', facecolor='white')
print(f"Saved: {outpath}")
plt.close()