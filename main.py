#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight, step-by-step playbook to /output/entry.txt
(or $ENTRY_OUT for local testing). Stdlib only, no network,
no files read, fully deterministic.
"""

import os

ENTRY = """$0 to $500 in 72h - solo dev + AI assistant. Paid on completion via Upwork/Stripe.

H0-12 Upwork (Jobs: Shopify, posted <24h): Shopify store owner losing sales at checkout. Fix: audit + repair checkout flow, live test order. $150. DM: "Hi - your checkout drops buyers at payment. I fix it today for $150, paid only when a test order goes through. Free 10-min look?"
H12-36 Fiverr: SaaS founder, trial users never activate. Fix: 3-email onboarding sequence + in-app checklist. $150. Gig msg: "Your trials stall after signup - I'll ship a 3-email activation sequence in 24h for $150, paid on delivery."
H36-72 X DM (search "landing page help"): indie hacker, landing page converts under 1%. Fix: rewrite + rebuild landing page with AI, live same day. $200. DM: "Your page buries the offer - I'll rebuild it today for $200, paid when it goes live. Want the new headline now?"
Total: $150+$150+$200=$500 in 72h. Rule: fixed price, paid on completion, no free work."""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
