#!/usr/bin/env python3
"""
D/Pd loading ratio Z₁₂ classification and predicted filter effect.

Reproduces Table IV from the paper: loading ratio x mapped to Z₁₂ class
with predicted inverse filter strength.

Output: figures/loading_ratio.png
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
from src.z12_modes import mode_class, is_coprime

N = 12

# Scan loading ratios
x_values = np.linspace(0.01, 0.99, 500)
k_tilde_values = [(x * N) % N for x in x_values]
classes = [mode_class(int(round(k)) % N) for k in k_tilde_values]

# Assign filter strength: He-projection > compactified > coprime
strength_map = {"he-projection": 1.0, "compactified": 0.0, "coprime": -0.5}
strengths = [strength_map[c] for c in classes]

# Key loading ratios from Table IV
key_ratios = [
    (0.333, 4, "He-proj ★", "green"),
    (0.417, 5, "Coprime ✗", "red"),
    (0.500, 6, "Compact.", "grey"),
    (0.667, 8, "He-proj ★★", "green"),
    (0.833, 10, "Compact.", "grey"),
]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), height_ratios=[2, 1])

# Top panel: filter strength vs x
color_map = {"he-projection": "green", "compactified": "lightgrey", "coprime": "red"}
colors = [color_map[c] for c in classes]

for i in range(len(x_values) - 1):
    ax1.fill_between(
        [x_values[i], x_values[i + 1]],
        [strengths[i], strengths[i + 1]],
        alpha=0.4,
        color=colors[i],
    )

for x, k, label, color in key_ratios:
    s = strength_map[mode_class(k)]
    ax1.axvline(x=x, color=color, linestyle="--", alpha=0.7, linewidth=1.5)
    ax1.annotate(
        f"x={x:.3f}\nk̃={k}\n{label}",
        xy=(x, s),
        xytext=(x + 0.02, s + 0.3 if s >= 0 else s - 0.4),
        fontsize=8,
        ha="left",
        arrowprops=dict(arrowstyle="->", color=color),
    )

ax1.set_ylabel("Inverse filter effect", fontsize=12)
ax1.set_title("D/Pd Loading Ratio — Z₁₂ Classification", fontsize=13, fontweight="bold")
ax1.axhline(y=0, color="black", linewidth=0.5)
ax1.set_xlim(0, 1)
ax1.set_ylim(-1, 1.5)
ax1.grid(True, alpha=0.2)

# Bottom panel: k̃ vs x
ax2.plot(x_values, k_tilde_values, "k-", linewidth=1)
for x, k, label, color in key_ratios:
    ax2.plot(x, k, "o", color=color, markersize=10, zorder=5)
ax2.set_xlabel("D/Pd loading ratio x", fontsize=12)
ax2.set_ylabel("k̃_D = (x×12) mod 12", fontsize=12)
ax2.set_xlim(0, 1)
ax2.set_ylim(-0.5, 12)
ax2.set_yticks(range(0, 13))
ax2.grid(True, alpha=0.2)

# Shade coprime k̃ values
for k in [1, 5, 7, 11]:
    ax2.axhspan(k - 0.4, k + 0.4, alpha=0.1, color="red")

plt.tight_layout()

outpath = os.path.join(os.path.dirname(__file__), "..", "figures", "loading_ratio.png")
os.makedirs(os.path.dirname(outpath), exist_ok=True)
plt.savefig(outpath, dpi=150, bbox_inches="tight")
print(f"Saved: {outpath}")

# Print table
print()
print("Table IV — D/Pd Loading Ratio Classification")
print(f"{'x':>8s}  {'k̃_D':>4s}  {'Class':>14s}  {'Filter effect':>15s}")
print("-" * 50)
for x, k, label, _ in key_ratios:
    cls = mode_class(k)
    print(f"{x:8.3f}  {k:4d}  {cls:>14s}  {label:>15s}")

plt.show()
