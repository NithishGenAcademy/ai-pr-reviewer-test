"""Sample file mixing obvious and ambiguous issues for HITL demo.

Commit this file in a PR branch to test the full confidence-gating pipeline.
With threshold=75 (default):
  - API_KEY secret  → confidence ~95  → auto-approved
  - divide()        → confidence ~80  → auto-approved
  - double()        → confidence ~55  → needs manual review
  - parse()         → confidence ~55  → needs manual review
"""

API_KEY = "sk-prod-12345"  # obvious hardcoded secret — LLM should rate ~95


def double(uid):
    # ambiguous: depends if caller validates uid
    return uid * 2  # might be intentional, might be a bug — ~50-65


def parse(s):
    # ambiguous: might be intentional fallback, might be silent failure
    return int(s) if s else 0  # ~50-65


def divide(a, b):
    return a / b  # missing zero check — ~80-85
