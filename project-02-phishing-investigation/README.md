# Project 2 — Phishing Investigation

**Case PHISH-001 · Verdict: Likely phishing · Confidence: Moderate**

## What did I build and why?

I investigated a publicly available email that claimed to be from Bradesco/Livelo. I worked through the evidence the way a SOC analyst would, from the sender and requested action to the link destination, enrichment, and recommended response.

## What did I do?

1. **Reviewed the headers.** I compared `From` and `Return-Path`, checked for `Reply-To`, and recorded the receiver’s authentication results. SPF and DMARC returned temporary errors, DKIM was absent, and composite authentication failed.
2. **Decoded the body as text with PowerShell.** Both “Clique aqui” and “Resgatar Agora” pointed to the same external destination. The email claimed the points expired that day. I extracted the destination without visiting it.
3. **Enriched the indicators.** The corrected urlscan search returned zero results in the available 365-day window, which excluded September 2023. AbuseIPDB listed the sender IP under DigitalOcean (AS14061) with a 0% abuse confidence score and 13 reports on December 5, 2026. The reports’ relationship to the email remains unverified.
4. **Exported a prioritized IOC table with Python.** I recorded the URL and domain at priority 2 based on shared evidence, and the sender IP at priority 1 based on the receiving server’s header. The script exports analyst-assigned scores and recorded lookups offline.

## What did I conclude?

The claimed identity, same-day deadline, and external link support a likely phishing verdict. The evidence leaves historical landing-page behavior and recipient interaction unverified. In a live investigation, I would preserve the message, identify matching deliveries, quarantine confirmed copies, and review mail, web, and identity logs for recipient activity.

[Download the final Word report](PHISH-001-Final-Investigation-Report.docx) · [Python script](score_iocs.py) · [CSV output](PHISH-001-ioc-scores.csv)

Run `python score_iocs.py` in this folder to regenerate the CSV using Python’s standard library.

## Evidence

### 01 — PowerShell header extraction and recorded authentication results

![PowerShell header extraction and recorded authentication results](screenshots/01-PHISH-001-Email-Header-Evidence.webp)

### 02 — Decoded lure and defanged link destinations

![Decoded lure and defanged link destinations](screenshots/02-PHISH-001-Body-and-IOC-Evidence.webp)

### 03 — Corrected urlscan query and 365-day search limitation

![Corrected urlscan query and 365-day search limitation](screenshots/03-PHISH-001-Domain-Search-Limitation.webp)

### 04 — Sender IP reputation lookup dated December 5, 2026

![Sender IP reputation lookup dated December 5, 2026](screenshots/04-PHISH-001-Sender-IP-Enrichment.webp)

### 05 — Python priority scores and CSV export

![Python priority scores and CSV export](screenshots/05-PHISH-001-Python-IOC-Scoring.webp)

## Sample attribution

[Phishing Pot by Rafael Peixoto](https://github.com/rf-peixoto/phishing_pot) provided the source sample `email/sample-1.eml`. [Dataset maintainer](https://www.linkedin.com/in/rf-peixoto).
