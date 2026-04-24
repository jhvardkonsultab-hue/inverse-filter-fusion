"""
Z₁₂ element classification table for inverse filter design.

Design rule: Maximise He-projection (k̃ ∈ {4,8}) elements;
avoid coprime (k̃ ∈ {1,5,7,11}) elements.
"""

from .z12_modes import element_class

# Key fusion-relevant elements
FUSION_ELEMENTS = {
    "H":  1, "He": 2, "Li": 3, "Be": 4, "B":  5, "C":  6, "N":  7, "O":  8,
    "F":  9, "Ne": 10, "Na": 11, "Mg": 12, "Al": 13, "Si": 14, "P": 15, "S": 16,
    "Cl": 17, "Ar": 18, "K": 19, "Ca": 20, "Ti": 22, "V": 23, "Cr": 24,
    "Mn": 25, "Fe": 26, "Co": 27, "Ni": 28, "Cu": 29, "Zn": 30,
    "Zr": 40, "Mo": 42, "Pd": 46, "Ag": 47, "Sn": 50,
    "W":  74, "Pt": 78, "Au": 79, "Pb": 82, "U": 92,
}

# ITER-specific elements
ITER_ELEMENTS = {
    "Be": 4,   # First-wall
    "W": 74,   # Divertor
    "Zr": 40,  # Structural alloys
    "B": 5,    # Absent from first-wall
    "Al": 13,  # Absent from plasma region
    "Cu": 29,  # Magnets (not plasma-facing)
}


def classify_all(elements: dict = None) -> list:
    """Classify all elements and return sorted list."""
    if elements is None:
        elements = FUSION_ELEMENTS
    results = []
    for name, Z in sorted(elements.items(), key=lambda x: x[1]):
        info = element_class(Z)
        info["symbol"] = name
        results.append(info)
    return results


def filter_by_class(cls: str, elements: dict = None) -> list:
    """Return elements of a specific Z₁₂ class."""
    return [e for e in classify_all(elements) if e["class"] == cls]


def print_classification_table(elements: dict = None):
    """Print formatted classification table."""
    results = classify_all(elements)
    print(f"{'Symbol':>6s}  {'Z':>3s}  {'k̃':>3s}  {'Class':>14s}  {'Filter role':>12s}")
    print("-" * 50)
    for e in results:
        print(f"{e['symbol']:>6s}  {e['Z']:3d}  {e['k_tilde']:3d}  "
              f"{e['class']:>14s}  {e['filter_role']:>12s}")


if __name__ == "__main__":
    print("Z₁₂ Element Classification — Fusion-Relevant Elements")
    print("=" * 55)
    print_classification_table()
    print()

    print("He-projection elements (reinforce filter):")
    for e in filter_by_class("he-projection"):
        print(f"  {e['symbol']} (Z={e['Z']}, k̃={e['k_tilde']})")
    print()

    print("Coprime elements (counteract filter):")
    for e in filter_by_class("coprime"):
        print(f"  {e['symbol']} (Z={e['Z']}, k̃={e['k_tilde']})")
