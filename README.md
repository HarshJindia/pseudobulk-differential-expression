# Donor-aware pseudobulk differential expression

Aggregate raw single-cell counts within biological samples and comparison groups. Assess paired sample-level summaries and use an optional count-based edgeR paired design for formal differential expression.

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

## Interpretation and limitations

The Python signed-rank comparison acts on sample-level summaries. It does not substitute for a negative-binomial count model; biological replicates, rather than individual cells, define inference. In edgeR, the paired design assumes exactly one library per sample/group.

The Python example uses arbitrary identifiers and fixed random seeds; the tests check data integrity, not biological validation. The workflow is adapted from transferable analysis methods, with institution-specific code, sensitive metadata, and research datasets excluded.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **October 23 and November 20, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
