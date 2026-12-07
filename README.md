# Donor-aware pseudobulk differential expression

This workflow aggregates raw counts from single cell RNA seq by sample and group. It includes paired comparisons in Python and an optional edgeR analysis for differential expression.

![Synthetic example](examples/output/overview.svg)

*Illustrative synthetic results only; no private research data or unpublished findings.*

## Repository contents

- `pseudobulk.py`: reusable analysis functions
- `run_demo.py`: deterministic synthetic demonstration
- `examples/output/`: generated example figure and tables
- `tests/`: validation of important edge cases
- `R/`: optional R workflows

## Quick start

```bash
git clone https://github.com/HarshJindia/pseudobulk-differential-expression.git
cd pseudobulk-differential-expression
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

## Inputs and outputs

Raw integer cell-by-feature count matrix indexed by cell ID; metadata with the same cell IDs and sample/group columns. The edgeR script expects features by pseudobulk libraries, with matching `id`, `sample`, and `group` metadata.

The edgeR template is in `R/paired_edger.R`; install Bioconductor edgeR and consult the usage header. R runtime verification is not included.

## Statistical approach

The Python code compares sample summaries using the Wilcoxon signed rank test. For differential expression on raw pseudobulk counts, edgeR uses a negative binomial model with the paired design. The sample is the replicate, not the cell, and the edgeR template expects one library per sample and group.

The Python demo uses simulated counts and a fixed random seed. Its tests check aggregation and data handling. No unpublished data or institution-specific code is included.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
