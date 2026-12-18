# Sample iteration: When the amendment disagrees

We test contract-review changes in a private sandbox before they can affect a live result. Here’s a fictional example of what we look for and what has to pass before a change moves forward.

## The test deal

| Document | Payment clause |
| --- | --- |
| Original agreement | “Payment terms are Net 90 days from invoice date.” |
| Amendment | “Payment terms are Net 30 days from invoice date.” |

**What we’re guarding against:** A tool finds the Net 90 quote, marks it verified, and stops looking. The quote exists. The answer still isn’t ready to rely on.

**What the test expects:** Flag the conflict and show both clauses. If the governing term can’t be verified, leave the payment term unverified rather than guessing. This test doesn’t decide which document legally controls.

## How we sandbox a change

1. **Write the failure down first.** Make the conflict a repeatable test. Include a clean agreement so we can tell whether the fix still recognizes valid terms.
2. **Test in isolation.** Use fictional inputs and compare the updated result against the same sample deal. An unrelated change to the score, leakage estimate, or option totals calls for an explanation before release.
3. **Ask someone else to reproduce it.** In a recent sandbox iteration, a check passed locally but failed from a clean checkout. We fixed the test packaging and sent the corrected version back for a clean rerun. A local green check wasn’t enough.
4. **Promote only what passed.** The sandbox stays private. The reviewed change moves to production only after the release checks pass and there’s a way to roll it back.

This is a process sample, not a claim that this change is live. The contract is fictional; customer documents, internal scoring rules, and the production implementation are not included.
