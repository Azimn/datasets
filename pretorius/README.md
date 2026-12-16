# Project Pretorius: Master Character Corpus v0.1.0

First source-derived candidate toward v1.0 (10,000 curated records). This is not a trained or qualified character model.

## Actual import

500 authored opinions and 174 contextual rejoinder candidates from the pinned Pretorius 2015 commit ce85356e785ed6375ded632e6a7754957809db1b. 619 training and 55 development-validation records. 0 excluded entries. No independent test set yet. Exact authored answers are preserved except em dash normalization and whitespace normalization; visitor prompts are constructed from source topic labels or rejoinder classes and are not observed conversations. Review those prompts and answers for naturalness, especially challenge follow-ups, before training. Opinion-heavy v0.1 is deliberately not the target distribution.

## Files

- `corpus/candidates.jsonl`: provenance-rich candidate records; each family shares a partition.
- `exports/train.jsonl` and `exports/validation.jsonl`: provisional messages-only Unsloth-compatible JSONL; not release-qualified.
- `manifest.json`: pinned source inventory and excluded entries.
- `character-guide.md`: working portrayal specification.
- `validate.py`: offline structural checks and export correspondence.

Run `python pretorius/validate.py` from the repository root. No dependencies or model download required. Do not use validation as independent evaluation. Before a training release, review all candidates, reconstruct natural context, enforce biography/source boundaries, audit near duplicates across all sources and create an independently authored test set. Do not publish private archives, film transcripts, or third-party material without appropriate rights. External memory remains authoritative. Distinguish authored backstory, reconstructed events, observed simulated experiences, film facts and historical facts. No model has been trained.
