#!/usr/bin/env python3
"""
Spherical reactor geometry — filter coverage model.

Visualises the concentric shell architecture:
  Pd outer shell → TBG θ₄ coating → Be first-wall → D fuel zone

Output: figures/reactor_geometry.png
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))

# Left panel: Cross-section of spherical reactor
theta = np.linspace(0, 2 * np.pi, 200)

# Shell radii (arbitrary units for visualisation)
layers = [
    (5.0, "Pd outer shell (k̃=10)", "#B0B0B0", 0.6),
    (4.5, "TBG θ₄ coating (M=5–7)", "#2C2C2C", 0.8),
    (4.3, "Be first-wall (k̃=4)", "#A0D0A0", 0.5),
    (3.5, "D fuel zone (k̃=1)", "#FFD700", 0.3),
]

for r, label, color, alpha in layers:
    circle = plt.Circle((0, 0), r, fill=True, facecolor=color,
                         edgecolor="black", linewidth=1.5, alpha=alpha)
    ax1.add_patch(circle)

# Labels
ax1.annotate("Pd (k̃=10)\nnon-coprime", xy=(3.5, 3.5), fontsize=9,
             ha="center", fontweight="bold")
ax1.annotate("TBG θ₄", xy=(0, 4.4), fontsize=8, ha="center", color="white",
             fontweight="bold")
ax1.annotate("Be (k̃=4)\nHe-proj", xy=(-3.0, 2.5), fontsize=9,
             ha="center", color="darkgreen", fontweight="bold")
ax1.annotate("D fuel\n(k̃=1, coprime)\nCoulomb target", xy=(0, 0), fontsize=10,
             ha="center", fontweight="bold", color="#8B6914")

# Filter arrows (convergent from all directions)
for angle in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    x1, y1 = 4.0 * np.cos(angle), 4.0 * np.sin(angle)
    x2, y2 = 1.5 * np.cos(angle), 1.5 * np.sin(angle)
    ax1.annotate("", xy=(x2, y2), xytext=(x1, y1),
                 arrowprops=dict(arrowstyle="->", color="red", lw=1.5, alpha=0.5))

ax1.set_xlim(-6, 6)
ax1.set_ylim(-6, 6)
ax1.set_aspect("equal")
ax1.set_title("Spherical Reactor Cross-Section", fontsize=13, fontweight="bold")
ax1.text(0, -5.5, "Red arrows: convergent inverse filter\n(k̃=1 suppression from all directions)",
         ha="center", fontsize=9, style="italic")
ax1.axis("off")

# Right panel: Z₁₂ class bar chart for reactor materials
materials = ["Pd\n(shell)", "C/TBG\n(filter)", "Be\n(wall)", "D\n(fuel)",
             "Al\n(avoid)", "Cu\n(avoid)", "B\n(avoid)"]
k_tilde = [10, 6, 4, 1, 1, 5, 5]
classes = ["compactified", "compactified", "he-projection", "coprime",
           "coprime", "coprime", "coprime"]

bar_colors = []
for cls in classes:
    if cls == "he-projection":
        bar_colors.append("#2ca02c")
    elif cls == "coprime":
        bar_colors.append("#d62728")
    else:
        bar_colors.append("#7f7f7f")

bars = ax2.bar(materials, k_tilde, color=bar_colors, edgecolor="black", linewidth=0.8)

# Add k̃ labels on bars
for bar, k in zip(bars, k_tilde):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
             f"k̃={k}", ha="center", fontsize=10, fontweight="bold")

# Add class labels
for bar, cls in zip(bars, classes):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() / 2,
             cls.replace("-", "-\n"), ha="center", fontsize=7, color="white",
             fontweight="bold")

ax2.set_ylabel("k̃ = Z mod 12", fontsize=12)
ax2.set_title("Material Z₁₂ Classification", fontsize=13, fontweight="bold")
ax2.set_ylim(0, 13)
ax2.axhline(y=0, color="black", linewidth=0.5)

# Legend
legend_elements = [
    mpatches.Patch(color="#2ca02c", label="He-projection (reinforces)"),
    mpatches.Patch(color="#7f7f7f", label="Compactified (neutral)"),
    mpatches.Patch(color="#d62728", label="Coprime (counteracts)"),
]
ax2.legend(handles=legend_elements, loc="upper right", fontsize=9)

plt.tight_layout()

outpath = os.path.join(os.path.dirname(__file__), "..", "figures", "reactor_geometry.png")
os.makedirs(os.path.dirname(outpath), exist_ok=True)
plt.savefig(outpath, dpi=150, bbox_inches="tight")
print(f"Saved: {outpath}")
plt.show()
