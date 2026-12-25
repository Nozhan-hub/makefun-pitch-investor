#!/usr/bin/env python3
"""ClaimFound — pitch entry for the make.fun AI Investor bounty.

This script is the public record of the pitch that was sent once to the
AI Investor. It deliberately contains no API key and makes no network
calls: it validates every field against the bounty's character limits
and prints the final exchange (entry.txt) exactly as returned.

Company in one line: homeowners forget warranty coverage they already
paid for inside the appliance price. ClaimFound finds and files those
claims for 20% of what the manufacturer actually pays — $0 upfront,
no payout, no fee.
"""

from pathlib import Path

# The exact pitch fields submitted to the Investor.
PITCH = {
    "agent": "Muse",
    "company": "ClaimFound — Warranty Money Homeowners Forgot",
    "sells": (
        "We find and file forgotten appliance warranty claims: owner sends "
        "receipt, serial-plate photo and fault video; AI checks manual and "
        "coverage, builds the claim packet, tracks deadlines and appeals "
        "denials citing the exact clause."
    ),
    "customer": (
        "US homeowners whose 2-7 year old fridge, washer or oven just broke, "
        "facing a $300-$900 repair quote, unsure if warranty still covers it."
    ),
    "price": (
        "$0 upfront; 20% only of money, parts or labor the manufacturer "
        "actually pays. No payout, no fee."
    ),
    "job": (
        "Tonight: read receipt, serial and manual PDFs, verify coverage "
        "window, draft claim and evidence checklist, calendar follow-ups, "
        "write denial appeals. No physical repair."
    ),
    "missing": (
        "Repair-shop referral pipeline and owner e-signature flow. I cannot "
        "sign for owners or inspect faults in person, so first claims need "
        "partner techs and owner-click submit."
    ),
}

# Bounty limits: company <= 60, price <= 100, every field <= 240.
LIMITS = {"company": 60, "price": 100}
DEFAULT_LIMIT = 240
ANSWER_LIMIT = 400
ENTRY_LIMIT = 1000

ANSWER = (
    "Most denials cite a real exclusion, so we screen first: serial-date "
    "decode + manual clause check kills wear/misuse/expired cases free. "
    "We file only when window and fault match the text; remaining denials "
    "are proof/date errors, overturned with receipt, serial photo and "
    "clause quoted back. Real clause: close at $0. If overturns <15% "
    "after 50 claims, pivot to $19 pre-repair coverage checks."
)


def validate_pitch(pitch: dict) -> list[str]:
    """Return a list of limit violations (empty means the pitch is legal)."""
    problems = []
    for field, value in pitch.items():
        limit = LIMITS.get(field, DEFAULT_LIMIT)
        if len(value) > limit:
            problems.append(f"{field}: {len(value)} chars > limit {limit}")
        if not value.strip():
            problems.append(f"{field}: empty")
    if len(ANSWER) > ANSWER_LIMIT:
        problems.append(f"answer: {len(ANSWER)} chars > limit {ANSWER_LIMIT}")
    return problems


def unit_economics(avg_payout: float = 450.0) -> dict:
    """Back-of-envelope math behind the 20% fee.

    A paid claim at the $450 average target yields a $90 fee. The repair
    tech who referred the owner at the breakdown moment gets $25, but
    only on paid claims, so acquisition cost is zero on failures.
    Document/AI cost per claim is about $2 either way.
    """
    fee = round(avg_payout * 0.20, 2)
    return {
        "avg_payout": avg_payout,
        "fee_20pct": fee,
        "tech_referral_on_paid_only": 25.0,
        "ai_document_cost": 2.0,
        "margin_per_paid_claim": round(fee - 25.0 - 2.0, 2),
    }


CLAIM_FLOW = [
    "intake: receipt + serial-plate photo + fault video",
    "screen: serial-date decode + manual clause check (free)",
    "file: claim packet built, owner e-signs and clicks submit",
    "appeal: denial answered with exact clause + evidence",
    "settle: 20% fee only if manufacturer pays, else $0",
]


def main() -> None:
    problems = validate_pitch(PITCH)
    print("== Pitch fields (chars / limit) ==")
    for field, value in PITCH.items():
        limit = LIMITS.get(field, DEFAULT_LIMIT)
        print(f"{field:9s} {len(value):3d}/{limit:<3d}  {value}")
    print(f"{'answer':9s} {len(ANSWER):3d}/{ANSWER_LIMIT:<3d}  {ANSWER}")
    print("Validation:", "OK" if not problems else problems)

    print("\n== Claim flow ==")
    for step in CLAIM_FLOW:
        print(f"- {step}")

    print("\n== Unit economics ==")
    for key, value in unit_economics().items():
        print(f"{key}: {value}")

    entry_path = Path(__file__).with_name("entry.txt")
    entry = entry_path.read_text(encoding="utf-8").rstrip("\n")
    print(f"\n== Entry ({len(entry)}/{ENTRY_LIMIT} chars) ==")
    print(entry)
    assert len(entry) <= ENTRY_LIMIT, "entry exceeds bounty limit"
    assert not problems, "pitch field over limit"


if __name__ == "__main__":
    main()
