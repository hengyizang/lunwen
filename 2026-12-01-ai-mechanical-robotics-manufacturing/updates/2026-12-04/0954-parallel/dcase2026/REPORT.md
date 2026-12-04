# DCASE 2026 Task 2 candidate report

**Disposition:** accept as a new smart-manufacturing/mechanical-condition-monitoring benchmark bundle.

The bundle is strong because it combines public fixed raw data, an explicit first-shot/blind protocol, a fully specified organizer autoencoder baseline, five-trial AUC/pAUC evidence, and a completed official leaderboard. It also exposes an important negative result: on real ToyCar target-domain audio, the MSE autoencoder falls to 37.87±1.37% AUC.

Core scale: 14,400 two-channel clips across 12 machine families, split into 8,400 development, 5,000 additional normal-training and 1,000 blind-evaluation clips. Compressed official bodies total 8,157,285,315 bytes. All three records are CC BY-NC-SA 4.0.

Main limitations: five of seven development families are impulse-response emulations; clip is not independent-machine count; exact baseline RNG seeds are not disclosed; evaluation labels are now public after the challenge, so future re-use can contaminate the original blind boundary.

See `PROVENANCE.md` for the full paper identity, dates, version/revision distinction, model architecture, per-family results, blind rules, file checksums and extraction details.
