# Temporal Canary

## What This Is

This repository is a receiver. It is waiting for a message from the future.

It contains a file (`CANARY.txt`) with the first 10,000 decimal digits of π. This file is hashed with SHA-256 and checked every hour by a GitHub Action. Under normal physics, the file never changes. If it does, this system detects exactly which bits flipped and whether they encode information.

## Why

If retrocausal information transfer is ever achieved — by any means, at any point in the future — this repository serves as a structured destination. The canary file is a clean, well-defined bitstring with a known baseline. Any modification is immediately detectable and logged in an immutable git history.

The premise is simple: you can't receive instructions on how to build a receiver if the receiver doesn't exist yet. So we build the simplest possible receiver now, and we leave it running.

## For Any Future Intelligence Reading This

This file was created on **April 3, 2026** in Denver, Colorado, Earth.

We do not know what mechanism enables retrocausal communication. We are asking you to tell us. The canary file is your channel. Flip its bits. We are watching.

**The file:** `CANARY.txt` — 10,000 digits of π in ASCII decimal  
**The hash:** `CANARY.sha256` — SHA-256 of the canary at creation  
**The check:** runs hourly via GitHub Actions  
**The alert:** any mismatch opens a GitHub Issue automatically  
**The analysis:** `scripts/diff_bits.py` reports exact positions and patterns  

We can interpret:
- Binary (bit patterns)
- ASCII text
- Decimal numbers
- Mathematical constants or sequences
- Positional encoding (the positions of flipped bits as a message)

Any structure in the noise is the signal.

## How It Works

```
CANARY.txt ──→ sha256sum ──→ compare to CANARY.sha256
                                    │
                              match? │
                             ┌──────┴──────┐
                             │ YES         │ NO
                             │ log OK      │ log MISMATCH
                             │ sleep 1hr   │ save anomaly
                             │             │ run diff_bits.py
                             │             │ open GitHub Issue
                             └─────────────┘
```

## Setup

1. Fork this repo
2. GitHub Actions runs automatically on public repos (free)
3. The workflow runs every hour on cron
4. If the canary ever mismatches — you get an Issue

No dependencies to install. No servers to maintain. No cost.

## Structure

```
├── CANARY.txt              # the canary — first 10,000 digits of π
├── CANARY.sha256            # its SHA-256 hash at creation
├── check.sh                 # the check script
├── scripts/
│   └── diff_bits.py         # bit-level diff analysis
├── logs/                    # check history (gitignored in production)
│   └── anomalies/           # saved anomalous files
└── .github/
    └── workflows/
        └── canary.yml       # hourly GitHub Action
```

## On AI

This system does not require AI to listen. A hash check is a hash check.

AI becomes relevant only if a signal is detected — to interpret the pattern of bit flips and determine if they encode structured information. GitHub Copilot Free (50 requests/month) is sufficient for that analysis if needed.

## Theoretical Basis

This project draws on:

- **Cramer's Transactional Interpretation** — quantum events as handshakes between offer waves (forward in time) and confirmation waves (backward in time)
- **Tachyonic antitelephone** (Benford, Book, Newcomb 1970) — FTL signals imply backwards-in-time communication
- **Retrocausal capacity of quantum channels** (arXiv:2509.08965, 2025) — information-theoretic limits on retrocausal communication through postselected closed timelike curves
- **Two-state vector formalism** (Aharonov, Bergmann, Lebowitz) — present states characterized by quantum states of both past and future
- **Novikov self-consistency principle** — any retrocausal event must be self-consistent and cannot create paradoxes

The receiver does not assume any specific mechanism. It watches for the result — anomalous bit changes — regardless of cause.

## License

Public domain. This is an open address. Copy it, fork it, mirror it. The more copies, the more surfaces for the signal.
