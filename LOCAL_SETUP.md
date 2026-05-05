# Local Workspace Notes

This repository is a curated dataset index, not an application service. The only bundled sample data in this clone is:

- `Datasets/titanic.csv.zip`

## Useful local entry points

- Update the repository: `.\sync-repo.ps1`
- Run the sample analysis: `.\run-analysis.ps1`

## What the analysis script does

The Titanic analysis script reads the zipped CSV directly and writes results into `outputs/`:

- `outputs/titanic_summary.json`
- `outputs/titanic_survival_by_sex.csv`
- `outputs/titanic_survival_by_class.csv`

## Notes

- The workspace already has a bundled Python runtime, so there is no separate environment setup required for the sample analysis.
- `Datasets/titanic_extracted/` is ignored locally so ad hoc inspection does not pollute git status.
