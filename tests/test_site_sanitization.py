from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent


def test_index_sanitization_and_links():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    required = [
        "https://www.linkedin.com/in/waheed-ahmad-finance/",
        "https://www.linkedin.com/services/page/5942893489858b0108/",
        "https://github.com/waheedca321/bank-gateway-tieout-validator",
        "https://github.com/waheedca321/monthly-close-reconciliation-gate",
        "https://github.com/waheedca321/qbo-xero-bank-recon-showcase",
        "https://www.upwork.com/freelancers/~01c604173bcd0a5bcb",
        "ACCA Finalist (March 2027)",
        "100% synthetic",
    ]
    for item in required:
        assert item in html, f"Missing required element: {item}"

    forbidden = [
        r"\bLSE\b",
        r"Lahore School",
        r"\bMCB\b",
        r"1-Link",
        r"\bRaast\b",
        r"FoxPro",
        r"Dec\s*2026",
        r"December\s*2026",
        r"waheedlse",
        r"(?<![A-Za-z])[A-Za-z]:[/\\]",
        r"\+\d{1,3}[\s-]?\d{3}",
        r"03\d{2}[-\s]?\d{7}",
        r"@",
    ]
    for pat in forbidden:
        assert not re.search(pat, html, re.IGNORECASE), f"Forbidden pattern matched: {pat}"
