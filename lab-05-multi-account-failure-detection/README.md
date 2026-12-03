# Lab 5 — Multi-Account Failed Sign-In Detection

## What did I build and why?

I built a Splunk search that flags three or more distinct accounts with failed sign-ins from the same source IP in a five-minute bucket. This pattern is consistent with password spraying and gives a SOC analyst a starting point for triage. The distinct-account threshold lets the search distinguish this pattern from repeated failures against a single account.

This exercise completes the synthetic validation milestone for **Project 1 — Detection Lab**. It builds on the [repeated failed-login alert](../lab-03-failed-login-detection/README.md) and [domain account lockout verification](../lab-04-account-lockout-verification/README.md).

## How did I validate the rule?

I used `makeresults` in Splunk Search & Reporting to generate six sample rows labeled with Windows failed-sign-in Event Code `4625`. The search put the rows into a five-minute bucket, grouped them by source IP, and applied a threshold of three distinct accounts.

```spl
| makeresults
| eval sample=split("192.0.2.10:alice,192.0.2.10:bob,192.0.2.10:carol,192.0.2.20:dana,192.0.2.20:dana,192.0.2.20:dana", ",")
| mvexpand sample
| eval source_ip=mvindex(split(sample,":"),0), account=mvindex(split(sample,":"),1), EventCode=4625
| bin _time span=5m
| stats count AS failed_signins dc(account) AS distinct_accounts values(account) AS accounts BY _time source_ip
| where distinct_accounts >= 3
```

## What did I observe?

| Test case | Source IP | Failed sign-ins | Distinct accounts | Observed result |
|---|---|---:|---:|---|
| Failures across multiple accounts | `192.0.2.10` | 3 | 3 | One result containing `alice`, `bob`, and `carol` |
| Repeated failures against one account | `192.0.2.20` | 3 | 1 | No result for `dana` |

![Splunk Statistics showing one source with three failed sign-ins across three distinct accounts](screenshots/Splunk-Multi-Account-Failure-Detection.webp)

## What does the test establish?

The test verified that the SPL returned the multi-account pattern and excluded the single-account comparison. All six rows were generated in the search. Live Windows field mapping, scheduled alert execution, and performance on real authentication traffic remain unverified for this rule. The three-account threshold is a lab setting, and fixed time buckets can split activity that occurs across a bucket boundary.
