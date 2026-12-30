"""Decide which companies to write to, keeping fit and timing as two numbers.

Every point awarded comes with its explanation. Run `python prospect_fit.py` to
execute the checks and see three made-up companies assessed. It needs only the
standard library. FIT_RULES and TIMING_RULES hold example values: put in yours.

Nothing is assumed. A missing fact earns zero, and so does an event with no link.
"""
from dataclasses import dataclass, field
from datetime import date

MINIMUM_FIT = 60
CHECKED_COUNTRIES = {"GB", "US"}  # add a country once you have read its rules


def staff_in_range(facts):
    headcount = facts.get("staff")
    return headcount is not None and 20 <= headcount <= 200


# (label, points, rule). Facts nobody has established are simply absent or None.
FIT_RULES = [
    ("works in a trade we know", 30, lambda facts: facts.get("trade") in {"dental", "field service", "logistics"}),
    ("employs 20 to 200", 30, staff_in_range),
    ("runs at least two sites", 20, lambda facts: (facts.get("sites") or 0) >= 2),
    ("books customers in by phone", 20, lambda facts: facts.get("phone_booking") is True),
]
# label: (points, how many days the evidence stays valid)
TIMING_RULES = {
    "advertising the role we help": (40, 90),
    "opened a site": (30, 180),
    "appointed an operations lead": (30, 180),
}


@dataclass(frozen=True)
class Event:
    label: str
    spotted: date
    link: str

    def is_usable(self, on: date, valid_days: int) -> bool:
        return self.link.startswith("https://") and 0 <= (on - self.spotted).days <= valid_days


@dataclass
class Prospect:
    name: str
    country: str
    facts: dict
    events: list = field(default_factory=list)
    do_not_contact: str = ""  # the reason, such as "competitor", "customer" or "opted out"


@dataclass
class Assessment:
    name: str
    decision: str = ""
    fit: int = 0
    timing: int = 0
    reasons: list = field(default_factory=list)


def barred(prospect: Prospect) -> str:
    """Grounds for removal that no score can outweigh."""
    if prospect.do_not_contact:
        return f"remove: {prospect.do_not_contact}"
    if prospect.country not in CHECKED_COUNTRIES:
        return "remove: we have not checked this country"
    return ""


def assess(prospect: Prospect, on: date) -> Assessment:
    outcome = Assessment(prospect.name, decision=barred(prospect))
    if outcome.decision:
        return outcome

    for label, points, rule in FIT_RULES:
        if rule(prospect.facts):
            outcome.fit += points
            outcome.reasons.append(f"fit +{points}, {label}")

    already_used = set()
    for event in prospect.events:
        if event.label not in TIMING_RULES or event.label in already_used:
            continue  # a second advert is not a second reason
        points, valid_days = TIMING_RULES[event.label]
        if not event.is_usable(on, valid_days):
            outcome.reasons.append(f"not counted, {event.label}: expired or lacks a link")
            continue
        already_used.add(event.label)
        outcome.timing += points
        outcome.reasons.append(f"timing +{points}, {event.label}: {event.link}")

    if outcome.fit < MINIMUM_FIT:
        outcome.decision = f"pass over: fit under {MINIMUM_FIT}"
    elif outcome.timing == 0:
        outcome.decision = "wait: nothing timely to say"
    else:
        outcome.decision = "write"
    return outcome


ASSESSED_ON = date(2026, 12, 15)
VACANCY = Event("advertising the role we help", date(2026, 12, 1), "https://example.com/jobs")


def run_checks() -> None:
    haulier = {"trade": "logistics", "staff": 90, "sites": 3}

    def trial(facts=haulier, events=(VACANCY,), country="GB", **other):
        return assess(Prospect("Trial", country, facts, list(events), **other), ASSESSED_ON)

    baseline = trial()
    assert (baseline.fit, baseline.decision) == (80, "write")
    # Removal comes first.
    assert trial(do_not_contact="opted out").decision == "remove: opted out"
    assert trial(country="DE").decision.startswith("remove")
    # Good fit alone is no reason to write.
    assert trial(events=[]).decision.startswith("wait")
    # Gaps in knowledge earn nothing.
    assert trial(facts={"trade": "logistics", "staff": None}).fit == 30, "a guess was rewarded"
    # Evidence must be recent, linked and counted once.
    assert trial(events=[Event(VACANCY.label, date(2026, 8, 1), VACANCY.link)]).timing == 0
    assert trial(events=[Event(VACANCY.label, VACANCY.spotted, "")]).timing == 0
    assert trial(events=[VACANCY, VACANCY]).timing == 40, "one event was counted twice"
    print("Fit and timing checks: all good.\n")


def show_examples() -> None:
    for prospect in (
        Prospect("Tidewater Freight", "GB", {"trade": "logistics", "staff": 90, "sites": 3}, [VACANCY]),
        Prospect("Maple Dental", "GB", {"trade": "dental", "staff": 9, "sites": 1}, [VACANCY]),
        Prospect("Ridgeway Haulage", "GB", {"trade": "logistics", "staff": 60, "sites": 2}),
    ):
        outcome = assess(prospect, ASSESSED_ON)
        print(f"{outcome.name:<19}fit={outcome.fit:<4}timing={outcome.timing:<4}{outcome.decision}")
        for reason in outcome.reasons:
            print(f"    {reason}")


if __name__ == "__main__":
    run_checks()
    show_examples()
