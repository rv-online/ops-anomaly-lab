# Ops Anomaly Lab

Python operational analytics project for spotting unusual service behavior and summarizing incident-prone signals.

## Why This Exists

Designed like a lightweight SRE analytics utility that turns noisy operational data into a prioritized anomaly view.

## What This Demonstrates

- signal scoring for noisy operational patterns
- compact analytics outputs that read like an ops review artifact
- clear, testable detection logic

## Architecture

1. event streams are shaped into service-level observations
1. anomaly heuristics score volatility and breach patterns
1. summaries package the most concerning services and periods

## Run It

```bash
python -m unittest
```

## Verification

Run `python -m unittest` to validate anomaly logic and reporting outputs.
