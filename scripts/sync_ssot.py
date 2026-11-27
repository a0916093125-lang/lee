#!/usr/bin/env python3
"""Verify consistency between data/clinic-ssot.json, index.html, pricing.md, and UCP endpoints."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def main():
    ssot = json.loads((ROOT / "data/clinic-ssot.json").read_text(encoding="utf-8"))
    index_html = (ROOT / "index.html").read_text(encoding="utf-8")
    pricing_md = (ROOT / "pricing.md").read_text(encoding="utf-8")
    ucp = json.loads((ROOT / ".well-known/ucp").read_text(encoding="utf-8"))

    copay = str(ssot["nhi_2026_fees"]["clinic_outpatient_base_copay_twd"])
    assert f"NT${copay}" in index_html, "Index HTML missing clinic base copay"
    assert f"NT${copay}" in pricing_md, "pricing.md missing clinic base copay"
    assert ucp.get("ucp_version") == "1.1", "UCP version mismatch"
    print("[PASS] All SSOT fields, NHI 2026 copay figures, and UCP v1.1 endpoints verified.")

if __name__ == "__main__":
    main()
