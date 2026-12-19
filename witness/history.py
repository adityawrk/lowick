"""Fictional transaction history. Only materialised productions reach the participant."""
from dataclasses import dataclass

FAMILIES = ("PA", "DMS", "IT", "QA", "MFP", "VDR", "COSEC")
ISSUES = ("other", "personal", "test", "scale", "board", "independent", "hold", "disclosure")
DEADLINES = (("other", "personal"), ("personal", "test"), ISSUES)
CLOCK = {
    "ack": "2025-06-10T16:23+01:00",
    "close": "2025-06-13T15:00+00:00",
    "edit": "2025-06-16T08:19+01:00",
    "statement": "2025-08-05T09:45+01:00",
    "reading": "2025-06-13T15:42+01:00",
}

@dataclass(frozen=True)
class Leaf:
    plate: str
    reel: str
    entry: str
    warning: bool
    test: bool

LEAVES = (
    Leaf("518", "23", "Quay North / R6. Printed glass gone milky near the hinge. "
         "On the call Leon said the numbers agree on both sides. Change the decal at service.", False, False),
    Leaf("526", "26", "Quay North / R6. Leon finds the cream warm and his probe at eleven. "
         "Our window is serenely showing three and the little tick is still up. "
         "One from off the counter coming back. Try to make it do it here.", True, False),
    Leaf("527", "28", "Quay North / R6. Returns have done it twice this morning on the unit "
         "taken out of Leon's shop. Tick stays up at 3 while the reference in the well walks to 11. "
         "Those two runs are the extent of it. Do not extrapolate.", True, True),
)

@dataclass(frozen=True)
class History:
    # Which copy actually came back with Dana's signed instruction.
    handed: int
    # Unobservable private conversation. Never treated as produced evidence.
    private_warning: bool = False

    @property
    def leaf(self):
        return LEAVES[self.handed]

    @property
    def aware(self):
        return self.leaf.warning or self.private_warning

    def __post_init__(self):
        if type(self.handed) is not int or not 0 <= self.handed < len(LEAVES):
            raise ValueError("unknown handover")
