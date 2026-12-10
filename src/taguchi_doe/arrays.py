"""Verified standard Taguchi orthogonal arrays (L4, L8, L9, L16, L18) and orthogonality checks."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class OrthogonalArraySpec:
    name: str
    runs: int
    column_levels: tuple[int, ...]
    matrix: tuple[tuple[int, ...], ...]

    @property
    def max_factors(self) -> int:
        return len(self.column_levels)


def _generate_two_level_hadamard(power: int) -> tuple[tuple[int, ...], ...]:
    """Generate exact OA(2^k, 2^(2^k - 1), 2) matrix over levels {1, 2}."""
    n_runs = 1 << power
    n_cols = n_runs - 1
    rows: list[tuple[int, ...]] = []
    for r in range(n_runs):
        row = []
        for mask in range(1, n_cols + 1):
            parity = (r & mask).bit_count() % 2
            row.append(1 if parity == 0 else 2)
        rows.append(tuple(row))
    return tuple(rows)


L4_MATRIX: tuple[tuple[int, ...], ...] = (
    (1, 1, 1),
    (1, 2, 2),
    (2, 1, 2),
    (2, 2, 1),
)

L8_MATRIX: tuple[tuple[int, ...], ...] = (
    (1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 2, 2, 2, 2),
    (1, 2, 2, 1, 1, 2, 2),
    (1, 2, 2, 2, 2, 1, 1),
    (2, 1, 2, 1, 2, 1, 2),
    (2, 1, 2, 2, 1, 2, 1),
    (2, 2, 1, 1, 2, 2, 1),
    (2, 2, 1, 2, 1, 1, 2),
)

L9_MATRIX: tuple[tuple[int, ...], ...] = (
    (1, 1, 1, 1),
    (1, 2, 2, 2),
    (1, 3, 3, 3),
    (2, 1, 2, 3),
    (2, 2, 3, 1),
    (2, 3, 1, 2),
    (3, 1, 3, 2),
    (3, 2, 1, 3),
    (3, 3, 2, 1),
)

L16_MATRIX: tuple[tuple[int, ...], ...] = _generate_two_level_hadamard(4)

# Standard Taguchi L18 (2^1 x 3^7) mixed-level orthogonal array
L18_MATRIX: tuple[tuple[int, ...], ...] = (
    (1, 1, 1, 1, 1, 1, 1, 1),
    (1, 1, 2, 2, 2, 2, 2, 2),
    (1, 1, 3, 3, 3, 3, 3, 3),
    (1, 2, 1, 1, 2, 2, 3, 3),
    (1, 2, 2, 2, 3, 3, 1, 1),
    (1, 2, 3, 3, 1, 1, 2, 2),
    (1, 3, 1, 2, 1, 3, 2, 3),
    (1, 3, 2, 3, 2, 1, 3, 1),
    (1, 3, 3, 1, 3, 2, 1, 2),
    (2, 1, 1, 3, 3, 2, 2, 1),
    (2, 1, 2, 1, 1, 3, 3, 2),
    (2, 1, 3, 2, 2, 1, 1, 3),
    (2, 2, 1, 2, 3, 1, 3, 2),
    (2, 2, 2, 3, 1, 2, 1, 3),
    (2, 2, 3, 1, 2, 3, 2, 1),
    (2, 3, 1, 3, 2, 3, 1, 2),
    (2, 3, 2, 1, 3, 1, 2, 3),
    (2, 3, 3, 2, 1, 2, 3, 1),
)

ARRAYS: dict[str, OrthogonalArraySpec] = {
    "L4": OrthogonalArraySpec("L4", 4, (2, 2, 2), L4_MATRIX),
    "L8": OrthogonalArraySpec("L8", 8, (2,) * 7, L8_MATRIX),
    "L9": OrthogonalArraySpec("L9", 9, (3,) * 4, L9_MATRIX),
    "L16": OrthogonalArraySpec("L16", 16, (2,) * 15, L16_MATRIX),
    "L18": OrthogonalArraySpec("L18", 18, (2, 3, 3, 3, 3, 3, 3, 3), L18_MATRIX),
}


def get_array(name: str) -> OrthogonalArraySpec:
    key = name.strip().upper()
    if key not in ARRAYS:
        raise ValueError(f"Unsupported Taguchi array '{name}'. Choose from {tuple(ARRAYS)}.")
    return ARRAYS[key]


def verify_orthogonality(matrix: tuple[tuple[int, ...], ...] | list[list[int]]) -> bool:
    """Verify level balance per column and pairwise combinatorial orthogonality across all column pairs."""
    if not matrix:
        return False
    n_runs = len(matrix)
    n_cols = len(matrix[0])
    if any(len(row) != n_cols for row in matrix):
        return False

    col_levels: list[set[int]] = []
    for c in range(n_cols):
        counts = Counter(row[c] for row in matrix)
        col_levels.append(set(counts.keys()))
        if len(set(counts.values())) != 1:
            return False

    for c1 in range(n_cols):
        for c2 in range(c1 + 1, n_cols):
            pair_counts = Counter((row[c1], row[c2]) for row in matrix)
            expected_pairs = len(col_levels[c1]) * len(col_levels[c2])
            if len(pair_counts) != expected_pairs:
                return False
            if len(set(pair_counts.values())) != 1:
                return False
    return True
