"""The UI audit's outline placement rule (ui_audit_place.outline_problems): outlines of objects cut by the image border may reach
past it (StarDist2D, NucleiSky), while a wrong scale or offset is still caught. A script, like every test here.
"""

import sys

import _paths  # noqa: F401  (must come first)
import numpy as np
from ui_audit_place import OUTLINE_MARGIN, outline_problems, whole_number_labels

HEIGHT, WIDTH = 384, 384
failures: list[str] = []


def square(y: float, x: float, half: float) -> np.ndarray:
    """A square outline centred on (y, x)."""
    return np.array(
        [[y - half, x - half], [y - half, x + half], [y + half, x + half], [y + half, x - half]], float
    )


def expect(name: str, problems: list[str], should_fail: bool) -> None:
    ok = bool(problems) == should_fail
    print("%s %s %s" % ("ok  " if ok else "FAIL", name, problems))
    if not ok:
        failures.append(name)


inside = [square(100, 100, 10), square(300, 200, 12)]
expect("outlines inside the image", outline_problems("o", inside, HEIGHT, WIDTH), False)
cut = [*inside, square(2, 380, 9)]  # a nucleus on the corner: vertices up to 7 px past two edges
expect("an outline cut by the border", outline_problems("o", cut, HEIGHT, WIDTH), False)
scaled = [o * 2 for o in inside]  # a 2x scale error moves the second outline to y 600
expect("a 2x scale error", outline_problems("o", scaled, HEIGHT, WIDTH), True)
shifted = [o + np.array([HEIGHT, 0]) for o in inside]  # an offset error: every outline below the image
expect("outlines off the image", outline_problems("o", shifted, HEIGHT, WIDTH), True)
edge = OUTLINE_MARGIN * WIDTH
far = [*inside, square(200, WIDTH - 0.5 + edge + 5, 4)]  # overlaps nothing and lies beyond the margin
expect("an outline beyond the margin", outline_problems("o", far, HEIGHT, WIDTH), True)

# a labels fixture with fractions or NaN goes through the "or file" row, not a napari Labels layer (which would round it)
for name, data, whole in [
    ("uint16 labels", np.array([[0, 1], [2, 3]], np.uint16), True),
    ("float labels with whole values", np.array([[0.0, 1.0], [2.0, 3.0]]), True),
    ("float labels with fractions", np.array([[0.0, 1.5], [2.0, 3.0]]), False),
    ("float labels with NaN", np.array([[0.0, np.nan], [2.0, 3.0]]), False),
]:
    ok = whole_number_labels(data) == whole
    print("%s %s" % ("ok  " if ok else "FAIL", name))
    if not ok:
        failures.append(name)

print("FAILURES:", failures or "none")
sys.exit(1 if failures else 0)
