# Contract Analyzer — Sample

A contract-review tool built by a deal desk operator: upload a contract, get the key points pulled out and the risky clauses flagged.

**This repository is a SAMPLE.** It shows a small excerpt of how the tool reads a contract — 3 of its checks. The production system runs a 51-point review — and counting, with regular updates — covering pricing, payment terms, renewal and termination, liability, SLAs, and legal/data clauses, plus behavioral pattern checks. **The full implementation is proprietary and is not published.**

## What's in this sample

`sample_clauses.py` — an excerpt of the clause parser: it finds dates, dollar amounts, and the contracting parties in raw contract text. In the production tool this is the first pass; the full review layers the complete 51-point check set, evidence highlighting, and a per-flag cost and recommended-action guide on top of it.

[Sample iteration: When the amendment disagrees](SAMPLE-ITERATION.md) shows how we test a change privately, reproduce failures, and decide when it’s ready to release.

## Why only a sample

The value of the tool is the review framework behind it — which clauses matter, what each one costs, and what to do about it — built from 15+ years of commercial contracts and deal desk work. That framework is the product, so it stays closed. This sample exists so you can see the workmanship.

## Contact

Fractional Deal Desk & Contract Management — contract review, deal structuring, and pricing operations for B2B companies.

© Joseph Conte. All rights reserved. This sample is published for evaluation purposes only; no license is granted to use, copy, or build on the production system.
