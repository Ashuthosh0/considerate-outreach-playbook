"""Hold back outreach drafts that contain mechanical mistakes.

Run `python draft_gate.py` for the checks and two sample drafts. It needs only
the standard library. Use it ahead of human review, never in place of it. The
gate has no opinion on whether a message deserves to be read, and a pass says
nothing about whether sending is lawful. Someone must approve every message.
"""
import re
from dataclasses import dataclass, replace
from datetime import date

WORD_LIMIT = 120
EVIDENCE_LIFE_DAYS = 180
WAY_OUT = re.compile(r"\b(unsubscribe|opt out|reply [\"']?(no|stop)\b)", re.I)
FAKE_THREAD = re.compile(r"\s*(re|fw|fwd)\s*:", re.I)
EMPTY_FIELD = re.compile(r"\{\{?\s*\w+\s*\}?\}|\[(first|last|company)[ _]?name\]", re.I)
STOCK_PHRASES = ("as discussed", "did you see my last", "hope this finds you well",
                 "just checking in", "loved your recent", "quick question")


@dataclass(frozen=True)
class Evidence:
    key: str
    wording: str     # copied from the page, letter for letter
    link: str
    found_on: date
    saved_page: str  # what the page said on the day it was read


@dataclass(frozen=True)
class Draft:
    subject: str
    body: str
    sign_off: str
    cites: tuple     # keys of the evidence it relies on

    def full_text(self) -> str:
        return "\n".join((self.subject, self.body, self.sign_off))


def flatten(text: str) -> str:
    """Lower case, with every run of white space reduced to a single space."""
    return " ".join(text.split()).lower()


def evidence_faults(draft: Draft, evidence: list, on: date) -> list:
    if not draft.cites:
        return ["relies on no evidence at all"]
    by_key = {item.key: item for item in evidence}
    faults = []
    for key in draft.cites:
        item = by_key.get(key)
        if item is None:
            faults.append(f"{key}: missing from the research sheet")
            continue
        if not item.link.startswith("https://"):
            faults.append(f"{key}: has no link behind it")
        wording = flatten(item.wording)
        if not wording or wording not in flatten(item.saved_page):
            faults.append(f"{key}: the page does not say this")
        if not 0 <= (on - item.found_on).days <= EVIDENCE_LIFE_DAYS:
            faults.append(f"{key}: expired, or carries a future date")
    return faults


def writing_faults(draft: Draft) -> list:
    faults = []
    length = len(draft.body.split())
    if length > WORD_LIMIT:
        faults.append(f"{length} words in the body, {WORD_LIMIT} allowed")
    if draft.body.count("?") > 2:
        faults.append("asks more than two questions")
    if FAKE_THREAD.match(draft.subject):
        faults.append("subject poses as part of an earlier thread")
    if EMPTY_FIELD.search(draft.full_text()):
        faults.append("a template field was never filled")
    text = flatten(draft.full_text())
    return faults + [f"stock phrase: {phrase}" for phrase in STOCK_PHRASES if phrase in text]


def sender_faults(draft: Draft, postal_address: str) -> list:
    faults = []
    if not WAY_OUT.search(draft.full_text()):
        faults.append("gives no way to opt out")
    address = flatten(postal_address)
    if not address or address not in flatten(draft.full_text()):
        faults.append("leaves out the postal address")
    return faults


def find_faults(draft: Draft, evidence: list, postal_address: str, on: date) -> list:
    """Collect every fault. When there are none, the draft may go to a human."""
    return evidence_faults(draft, evidence, on) + writing_faults(draft) + sender_faults(draft, postal_address)


OUR_ADDRESS = "12 High Street, Leeds"
CHECK_DATE = date(2026, 12, 15)
VACANCY = Evidence("F1", "Evening dispatcher (2 posts)", "https://example.com/jobs", date(2026, 12, 12),
                   "Work with us.  Evening dispatcher\n(2 posts). Closing date in January.")
SOUND_DRAFT = Draft(
    subject="Your evening dispatcher posts",
    body=("Hi Nina,\nI saw two evening dispatcher posts on your careers page. Are out-of-hours calls "
          "the reason?\nOur phone agents handle the routine ones at night and put urgent calls through to "
          "your on-duty engineer. That could be wrong for your firm.\nShall I send a two-page example?"),
    sign_off=f"Joe Rao, Example Ltd, {OUR_ADDRESS}\nYour team page is where I found your name. "
             "This is a sales email. If you want no more of them, reply \"no\".",
    cites=("F1",),
)


def run_checks() -> None:
    def verdict(evidence=(VACANCY,), **edits):
        return " | ".join(find_faults(replace(SOUND_DRAFT, **edits), list(evidence), OUR_ADDRESS, CHECK_DATE))

    assert verdict() == ""
    # Evidence
    assert "no evidence" in verdict(cites=())
    assert "missing from the research sheet" in verdict(cites=("F9",))
    assert "does not say this" in verdict(evidence=[replace(VACANCY, wording="named Haulier of the Year")])
    assert "expired" in verdict(evidence=[replace(VACANCY, found_on=date(2025, 1, 1))])
    # Writing
    assert "120 allowed" in verdict(body="word " * 121)
    assert "earlier thread" in verdict(subject="Re: our chat")
    assert "template field" in verdict(body="Hi {first_name}, hello")
    assert "template field" in verdict(body="Hi {{ first_name }}, hello")
    # Sender details
    assert "opt out" in verdict(sign_off=OUR_ADDRESS)
    assert "postal address" in verdict(sign_off="Reply stop to opt out")
    print("Draft gate checks: all good.\n")


if __name__ == "__main__":
    run_checks()
    careless = replace(SOUND_DRAFT, subject="Re: quick question", sign_off="Joe", cites=())
    for title, draft in (("Sound draft", SOUND_DRAFT), ("Careless draft", careless)):
        found = find_faults(draft, [VACANCY], OUR_ADDRESS, CHECK_DATE)
        print(f"{title}: {'held back' if found else 'pass to a human reader'}")
        for fault in found:
            print(f"  * {fault}")
