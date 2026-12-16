"""
SAMPLE — excerpt from the proprietary Contract Analyzer.

This file shows 3 checks from the production system's 51-point
review — and counting, with regular updates (dates, money, parties).
The full implementation — the complete review, evidence highlighting,
and per-flag cost and action guidance — is proprietary and is not
published.

© Joseph Conte. All rights reserved.
"""

import regex as re
from typing import Dict, Any

# ---------- Patterns (sample subset) ----------
DATE_RE = re.compile(
    r"\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)[\s,]+\d{1,2},\s*\d{4}\b|\b\d{4}-\d{2}-\d{2}\b",
    re.I,
)
MONEY_RE = re.compile(r"\b(?:USD\s*)?\$\s?\d[\d,]*(?:\.\d{2})?\b", re.I)
PARTY_RE = re.compile(r"(?i)\bbetween\s+([A-Z][\w\s,&.\-]+?)\s+and\s+([A-Z][\w\s,&.\-]+)")


# ---------- Function ----------
def parse_key_clauses_sample(text: str) -> Dict[str, Any]:
    """Return a sample subset of the analyzer's clause extraction."""
    return {
        "dates": DATE_RE.findall(text),
        "money": MONEY_RE.findall(text),
        "parties": PARTY_RE.findall(text),
        # Production version: 48 further checks across pricing, payment,
        # renewal/term, liability, SLA, legal/data, and behavioral
        # clusters — not included in this sample.
    }
