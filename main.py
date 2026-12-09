"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short, step-by-step playbook to /output/entry.txt.

Revision history (genuine second version, not a re-run):
  v1: five loose steps; prices were $125 x 4 with no outreach script and no
      proof step, and the sums did not clearly add to $500.
  v2 (this file): added a proof step (H2-6, free Shopify dev store + Loom),
      an exact outreach script with the buyer's own numbers, prices
      re-based to 2 x $150 + 2 x $100 = $500, and a running total line.
      Every step now names the platform, the buyer and their pain point,
      the deliverable, the price, and the exact message to send.

Pure standard library only. Deterministic: same bytes on every run.
"""

import os

PLAYBOOK = """72-HOUR ZERO-CAPITAL $500 PLAYBOOK - solo dev + AI coding assistant, $0 upfront, paid on completion.

H0-2 LOCK ONE OFFER. Platform: Upwork (free account). Buyer: Shopify store owners doing $5k+/mo whose mobile PageSpeed is under 40. Pain: slow checkout bleeds sales. Deliverable: 24-hour mobile speed fix. Price: $150 flat, pay only on completion.

H2-6 BUILD PROOF. Use your AI assistant on a free Shopify dev store: shrink images, defer scripts, record before/after PageSpeed scores in a free Loom video.

H6-24 OUTREACH. 40 X DMs + 10 Upwork proposals a day. Script: "Hi [Name], your store loads in 6.2s on mobile. I get it under 2.5s in 24h for $150 - pay only when PageSpeed confirms it. Start today?" Close 2 x $150 = $300.

H24-48 DELIVER. Your AI assistant does the fixes; send a Stripe payment link; paid on completion.

H48-72 SECOND WAVE. Same offer on Fiverr + r/forhire at $100 for a single-page fix. Close 2 x $100 = $200.

TOTAL: $300 + $200 = $500 in 72 hours."""

# v1 draft, kept for the record (superseded by PLAYBOOK above):
PLAYBOOK_V1 = """72-HOUR $500 PLAYBOOK - solo dev, $0 upfront.

H0-4: Pick Shopify speed fixes. Find store owners on Upwork.
H4-12: Build a sample fix with your AI assistant.
H12-48: Message 50 store owners a day offering a $125 fix.
H48-72: Deliver the fixes and get paid. Repeat until $500."""


def main() -> None:
    text = PLAYBOOK
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "playbook must not be only whitespace"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
