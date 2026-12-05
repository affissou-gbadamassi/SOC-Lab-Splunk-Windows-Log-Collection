"""Export the recorded PHISH-001 indicators and their lab priority scores."""

import csv
from pathlib import Path

link_evidence = "Same destination behind both email links, including Redeem Now"

indicators = [
    {
        "type": "URL",
        "indicator": "hxxps://blog1seguimentmydomaine2bra[.]me/",
        "priority_score": 2,
        "reason": link_evidence,
        "enrichment": "Historical reputation unverified",
    },
    {
        "type": "Domain",
        "indicator": "blog1seguimentmydomaine2bra[.]me",
        "priority_score": 2,
        "reason": "Hostname of the same URL, shared evidence",
        "enrichment": "September 2023 outside the available urlscan window",
    },
    {
        "type": "Sender IP",
        "indicator": "137[.]184[.]34[.]4",
        "priority_score": 1,
        "reason": "Sender IP recorded in Authentication-Results",
        "enrichment": "AbuseIPDB 2026-12-05: DigitalOcean AS14061, 0%, 13 reports",
    },
]

output = Path(__file__).with_name("PHISH-001-ioc-scores.csv")

with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(indicators[0]))
    writer.writeheader()
    writer.writerows(indicators)

print("PHISH-001 IOC priority scores")
for row in indicators:
    print(f"{row['type']}: {row['priority_score']} | {row['indicator']}")
    print(f"  Reason: {row['reason']}")
    print(f"  Enrichment: {row['enrichment']}")

print(f"\nCSV written: {output.name}")
