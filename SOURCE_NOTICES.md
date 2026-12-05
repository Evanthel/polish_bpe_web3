# Source attribution and provenance

## Educational starting point

This project started with the **Fabryka AI / Slayer byte-level BPE workshop**, part of the LLM-from-scratch course. The supplied course materials credit **Kacper Wikieł**. The [SlayerLabs course repository](https://github.com/slayerlabs/tokenizer) explains the exercise and collects participants' submissions.

Piotr Obiegły wrote the original `working.py` core following those workshop exercises, with approximately 95% manual authorship according to his own estimate. The controlled general-Polish/Web3 comparison, corpus preparation, metrics, bootstrap evaluation, tests and documentation extend that starting point. This portfolio edition and the supporting experiment tooling received substantial AI assistance.

Original course submission snapshot: [Evanthel/tokenizer, commit 5c9f80f4ee05033e7e9ccdc1b0a88d804cb96a48](https://github.com/Evanthel/tokenizer/tree/5c9f80f4ee05033e7e9ccdc1b0a88d804cb96a48/piotr_obiegly).

## English portfolio edition

Documentation, CLI messages, comments and generated summaries have been edited into English. Polish experimental text and casing contexts retain their original bytes. Every saved tokenizer is unchanged.

Original evaluation, training-wrapper and runtime-benchmark JSON records are preserved under `provenance/original_run/`. Their historical source hashes refer to the original files. `provenance/source_mapping.json` records the original and English core hashes, an executable-AST fingerprint, and the original protocol hash.

The change to `working.py` is **comments only**: its executable AST was checked against the original. `source_provenance.py` recognizes that exact documented transition when reusing the historical models. A change to the executable core does not pass this compatibility check. Fresh evaluations record the current English source hashes.

The English protocol is an editorial translation of the original plan, not a newly preregistered experiment. Metrics, hypotheses, bootstrap settings and decision rules are unchanged. The final report is a shorter English account of the same recorded experiment.

## Existing licenses and notices

- The existing **MIT notice for OpenAI tiktoken** is retained verbatim in [third_party/TIKTOKEN_LICENSE.txt](third_party/TIKTOKEN_LICENSE.txt), including its copyright statement.
- Dataset authorship, source revisions and per-record license identifiers are retained through the manifests and preparation pipeline. [DATA_SOURCES.md](DATA_SOURCES.md) documents them separately.
- Course materials retain their original attribution and terms. The course repository had no top-level LICENSE file when this edition was prepared; this project does not assign an invented license to those materials.
- This snapshot carries forward the existing licensing position and does not introduce a blanket project-wide license.

**Author: Piotr Obiegły** · [LinkedIn](https://www.linkedin.com/in/piotr-obiegly/)
