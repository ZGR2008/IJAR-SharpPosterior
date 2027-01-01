# IJAR-SharpPosterior — replication package (v1.0.0)

This repository is the public replication and verification package for the manuscript
**“Sharp posterior guarantees for sparse randomized decisions under uncertain class priors”**
by Guorui Zeng, Zhengju Li, Jing Luo and Fuxia Luo
(Jiujiang Polytechnic University of Science and Technology, Gongqingcheng, Jiujiang, Jiangxi 332020, China).

## What is included

- `code/exact_math/` — Python scripts used for exact-arithmetic verification of the
  finite-dimensional constructions, moments and projection identities reported in the
  Online Supplement and sensitivity notes.
- `code/Results/` — the corresponding exact results (`*.csv`, `*.txt`) and two technical
  summaries (`Projection.md`, `SharpByGraph.md`); `Replay.py` compares its fresh output
  against these files.
- `derived/empirical_checks/` — machine-readable audit summaries: empirical-number
  provenance, exact variance checks, negative-result anchors, qualifier counts, data-row
  inventory and figure metadata.
- `derived/frozen_summaries/` — aggregate diagnostic summaries (JSON) and the class-level
  baseline summary table. These are derived summaries, not row-level source data.
- `figures/` — the three manuscript figures, generated from recorded data or formulas.
- `sensitivity/Sensitivity.pdf` — additional local-stability and identity-sensitivity
  calculations.
- `verify_package.py` and `SHA256SUMS.txt` — integrity verification for this release.

## What is NOT included

No third-party raw dataset is redistributed here. In particular, this repository does not
contain raw images, raw sensor signals, per-participant records, medical records, home
sensor event logs, location traces, raw text corpora, row-level feature matrices, source
archives, person-level mappings or local working directories.

All 51 tagged data records and the seven companion benchmark reports are listed with
their original access links, licence findings, privacy assessment and sharing boundary in
the manuscript's Section S8, in `Human_Signoff_Pack/03_SecondaryUse_Prioritized.csv` and
`03b_S82_Report_Verification.csv` (internal audit records, not part of this repository).
Users who wish to refit models must obtain each dataset from its original provider under
that provider's terms.

## Reproducing the checks

Requirements: Python 3.12 with NumPy (the exact-arithmetic scripts also run with the
standard library only where noted in each file). No network access, GPU or proprietary
solver is required.

```bash
python verify_package.py
python code/exact_math/Cells.py
python code/exact_math/Replay.py
```

Expected behaviour: `verify_package.py` prints the number of checked files and `OK`.
The exact-arithmetic scripts print or write their own verification summaries; consult the
module docstrings for arguments. Empirical model fitting is not rerun by these scripts;
it requires the original datasets and the protocol in Section S8 of the Online Supplement.

## Licence and attribution

The authors' code in this repository is released under the MIT License (see `LICENSE`).
The derived tables, summaries and figures created by the authors are released under the
Creative Commons Attribution 4.0 International License (CC BY 4.0), subject to the rights
of the original data providers. Third-party raw materials are not part of this release.
If you use these materials, please cite the manuscript and this repository.

## Archive record

Release: v1.0.0 (2027-01-01). Public repository identifier:
<https://github.com/GuoruiZeng/IJAR-SharpPosterior>.
