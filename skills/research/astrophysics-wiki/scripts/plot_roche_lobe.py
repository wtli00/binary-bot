#!/usr/bin/env python3
"""Generate Roche equipotential diagram with L1, L2, L3 and outflow plumes.

Usage: python3 plot_roche_lobe.py [q] [output_path]
  q: mass ratio M2/M1 (default 1.0)
  output_path: output PNG path (default /Users/li/AI/CV/roche_lobe_L2_L3.png)

Requires: numpy, matplotlib, scipy
"""

import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.optimize import brentq

q = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
outpath = sys.argv[2] if len(sys.argv) > 2 else '/Users/li/AI/CV/roche_lobe_L2_L3.png'

mu = q / (1 + q)
x1, x2 = -mu, 1 - mu

def dphi_dx(x, mu):
    r1 = np.abs(x + mu)
    r2 = np.abs(x - (1 - mu))
    s1 = 1 if x + mu > 0 else (-1 if x + mu < 0 else 0)
    s2 = 1 if x - (1 - mu) > 0 else (-1 if x - (1 - mu) < 0 else 0)
    return s1/r1**2 + mu*s2/r2**2 - x

L1 = brentq(lambda x: dphi_dx(x, mu), -mu+0.001, 1-mu-0.001)
L2 = brentq(lambda x: dphi_dx(x, mu), 1-mu+0.01, 4.0)
L3 = brentq(lambda x: dphi_dx(x, mu), -4.0, -mu-0.01)

def roche_phi_1d(x, mu):
    r1 = np.abs(x + mu); r2 = np.abs(x - (1 - mu))
    return -1/r1 - mu/r2 - 0.5*x**2

Phi_L1, Phi_L2, Phi_L3 = roche_phi_1d(L1, mu), roche_phi_1d(L2, mu), roche_phi_1d(L3, mu)

fig, ax = plt.subplots(1, 1, figsize=(14, 7))
nx, ny = 600, 300
xv, yv = np.linspace(-2.5, 3.0, nx), np.linspace(-2.0, 2.0, ny)
X, Y = np.meshgrid(xv, yv)
r1 = np.sqrt((X - x1)**2 + Y**2)
r2 = np.sqrt((X - x2)**2 + Y**2)
Phi = -1/r1 - q/(1+q)/r2 - 0.5*(X**2 + Y**2)

levels = sorted(set(np.concatenate([
    np.linspace(-7, Phi_L3, 6), np.linspace(Phi_L3, Phi_L1, 8), np.linspace(Phi_L1, -0.4, 6)])))
levels = [l for l in levels if l > -8]

ax.contourf(X, Y, Phi, levels=levels, cmap='Blues_r', alpha=0.35, extend='min')
ax.contour(X, Y, Phi, levels=levels, colors='#333333', linewidths=0.12, alpha=0.35)
ax.contour(X, Y, Phi, levels=[Phi_L1], colors='#CC0000', linewidths=2.8, linestyles='--')
ax.contour(X, Y, Phi, levels=[Phi_L2], colors='#E07000', linewidths=2.2, linestyles='--')
ax.contour(X, Y, Phi, levels=[Phi_L3], colors='#E07000', linewidths=2.2, linestyles='--')

for cx in [x1, x2]:
    ax.add_patch(Circle((cx, 0), 0.07, color='black', zorder=10))
    ax.add_patch(Circle((cx, 0), 0.08, color='white', zorder=9))
    ax.add_patch(Circle((cx, 0), 0.065, color='#3366CC', alpha=0.7, zorder=10))

ax.plot(L1, 0, 'o', color='#CC0000', markersize=15, markeredgecolor='#880000', markeredgewidth=2, zorder=15)
ax.plot(L2, 0, 's', color='#E07000', markersize=15, markeredgecolor='#A04000', markeredgewidth=2, zorder=15)
ax.plot(L3, 0, 's', color='#E07000', markersize=15, markeredgecolor='#A04000', markeredgewidth=2, zorder=15)

for th, label, color, yoff in [(L1, 'L1', '#CC0000', 0.20), (L2, 'L2', '#E07000', 0.35), (L3, 'L3', '#E07000', 0.35)]:
    ax.annotate(label, (th, yoff), fontsize=15, fontweight='bold', color=color, ha='center')
ax.annotate('WD (primary)', (x1, -0.40), fontsize=12, ha='center', color='#3366CC', fontweight='bold')
ax.annotate('secondary\n(donor)', (x2, -0.40), fontsize=12, ha='center', color='#3366CC', fontweight='bold')

# L2/L3 plumes
for (tx_vals, sgn) in [((L2, L2+1.8, 40), 1), ((L3, L3-1.8, 40), -1)]:
    start, end, n = tx_vals
    tx = np.linspace(start, end, n)
    ty = 0.10 * np.abs(tx - start)**1.6
    for s in [1, -1]:
        ax.plot(tx, s*ty if sgn > 0 else s*ty, color='#E07000', linewidth=4.0, alpha=0.7, zorder=8)
        mid = len(tx)//2
        ax.annotate('', xy=(tx[mid+2], (s*ty[mid+2]) if sgn > 0 else s*ty[mid+2]),
                    xytext=(tx[mid-2], (s*ty[mid-2]) if sgn > 0 else s*ty[mid-2]),
                    arrowprops=dict(arrowstyle='->', color='#E07000', lw=2.5, alpha=0.7))

ax.set_xlim(-2.5, 3.0); ax.set_ylim(-2.0, 2.0); ax.set_aspect('equal')
ax.set_xlabel('x [binary separation a]', fontsize=14)
ax.set_ylabel('y [binary separation a]', fontsize=14)
ax.set_title(f'Roche Equipotentials (q={q}) — L1, L2, L3 with Outflow Plumes', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig(outpath, dpi=200, bbox_inches='tight', facecolor='white')
print(f"Saved: {outpath}")
plt.close()