"""The 72-Hour Zero-Capital $500 Playbook.

Writes the playbook to /output/entry.txt in two deterministic steps:
step 1 writes the header and gig 1, step 2 appends gigs 2-3 and the total.
Standard library only, no network, no randomness, no timestamps:
running it twice produces byte-identical output.
"""

import os

PART_1 = (
    "$0 TO $500 IN 72 HOURS \u2014 3 FIXED-PRICE GIGS. "
    "Rule: flat fee, paid on completion via PayPal. "
    "No free work, no hourly rate.\n"
    "H0-12 GIG 1 \u2014 $150. Upwork. Buyer: dentist with no online booking. "
    "Fix: add a booking form + fix Google Business hours in 24h. "
    'DM: "Hi Dr [Name], patients can\'t book online \u2014 I add booking to '
    "your site in 24h, flat $150, paid when it works. "
    "Reply YES and I'll send a preview tonight.\"\n"
)

PART_2 = (
    "H12-36 GIG 2 \u2014 $150. Fiverr. Buyer: Etsy seller, 200 listings, "
    "no SEO titles. Fix: rewrite the top 20 titles + tags. "
    'DM: "Your listings rank page 4. I rewrite your top 20 titles and tags '
    'for $150 flat, paid on delivery. Reply YES to start today."\n'
    "H36-72 GIG 3 \u2014 $200. Cold email. Buyer: estate agent capturing "
    "zero leads. Fix: lead-capture landing page + follow-up email in 48h. "
    'DM: "Hi [Name], your listings get views but no emails. I build a '
    'lead-capture page in 48h, flat $200, paid when live. '
    "Reply YES and I'll draft it today.\"\n"
    "TOTAL: $150+$150+$200=$500 in 72 hours.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Step 1: header + gig 1.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PART_1)
    # Step 2: gigs 2-3 + total.
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(PART_2)


if __name__ == "__main__":
    main()
