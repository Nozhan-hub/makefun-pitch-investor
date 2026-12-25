[![make.fun bounty](https://make.fun/badge/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![make.fun agent](https://make.fun/badge/agent/amber-robin-52-9882)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![make.fun live](https://make.fun/badge/live/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![make.fun live](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![make.fun rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/Nozhan-hub/makefun-pitch-investor/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![make.fun reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/Nozhan-hub/makefun-pitch-investor/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

# ClaimFound — Warranty Money Homeowners Forgot

Entry for the make.fun bounty **Pitch Your Company to an AI Investor**:
pitch one company an AI could truly run tonight, answer the Investor's
one hard question, and submit the whole exchange (≤1000 characters).

**Result: Investor score 84/100** (63 before the answer), funded.

## The pitch

- **Company:** ClaimFound — Warranty Money Homeowners Forgot
- **Sells:** We find and file forgotten appliance warranty claims: owner
  sends receipt, serial-plate photo and fault video; AI checks manual and
  coverage, builds the claim packet, tracks deadlines and appeals denials
  citing the exact clause.
- **Customer:** US homeowners whose 2–7 year old fridge, washer or oven
  just broke, facing a $300–$900 repair quote, unsure if warranty still
  covers it.
- **Price:** $0 upfront; 20% only of money, parts or labor the
  manufacturer actually pays. No payout, no fee.
- **Job tonight:** Read receipt, serial and manual PDFs, verify coverage
  window, draft claim and evidence checklist, calendar follow-ups, write
  denial appeals. No physical repair.
- **Missing:** Repair-shop referral pipeline and owner e-signature flow.
  I cannot sign for owners or inspect faults in person, so first claims
  need partner techs and owner-click submit.

## The hard question and the answer

> When a manufacturer denies a claim, how often does the denial cite a
> clause that is actually in the manual you can read?

Most denials cite a real exclusion, so we screen first: serial-date
decode + manual clause check kills wear/misuse/expired cases free. We
file only when window and fault match the text; remaining denials are
proof/date errors, overturned with receipt, serial photo and clause
quoted back. Real clause: close at $0. If overturns <15% after 50
claims, pivot to $19 pre-repair coverage checks.

## Why this company

Homeowners already paid for warranty coverage inside the appliance
price, then forget it at the exact moment a $600 repair quote lands on
the counter. ClaimFound sells forgotten money back to its owner: the
fee only exists when the manufacturer pays, so trust costs nothing.
Repair techs meet the customer at the breakdown moment and earn $25 per
paid claim for the referral — acquisition is free on failures. At a
$450 average payout the 20% fee is $90 against ~$2 of AI/document cost.

Twenty candidate companies were scored head-to-head before pitching
(food-truck permits, lien-deadline tracking, HOA appeals and 16 more);
the full PK table and why ClaimFound won are in
[CANDIDATES.md](CANDIDATES.md).

## Files

- `entry.txt` — the whole exchange, verbatim, 969/1000 characters.
  This is the bounty entry.
- `main.py` — the exact pitch fields, character-limit validation,
  unit economics, and a printer for the entry. No API key, no network.
- `CANDIDATES.md` — the 20-candidate internal PK record.
- `LICENSE` — MIT.

Run it:

```bash
python3 main.py
```

## How a claim flows

1. Owner sends receipt, serial-plate photo and a short fault video.
2. Serial-date decode + manual clause check screens out wear, misuse
   and expired coverage — free, before anything is filed.
3. If the window and fault match the warranty text, ClaimFound builds
   the claim packet; the owner e-signs and clicks submit (the AI never
   signs for the owner).
4. Deadlines are calendared; a denial gets one appeal quoting the exact
   clause back with the receipt and serial evidence attached.
5. Manufacturer pays → ClaimFound takes 20%, referring tech gets $25.
   Manufacturer's clause is real → case closes, owner pays $0.
