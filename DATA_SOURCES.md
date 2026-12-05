# Data sources, licenses and transformations

Corpora and full document records are generated locally with `python run_experiment.py --prepare`; they are not committed. The repository retains small manifests, source statistics and the fixed H2 probes. License identifiers describe individual source records, rather than a single license for the whole project.

## Wikipedia PL and Wikinews PL

- Source: [SlayerLab/polish-dynaword **v0.2.6**](https://huggingface.co/datasets/SlayerLab/polish-dynaword/tree/v0.2.6).
- Files: `data/wikipedia/wikipedia.parquet` and `data/wikinews/wikinews.parquet` in that revision.
- Prepared records retain `id`, `source`, `author`, `license`, cleaned `text`, `text_sha256` and available original dates and metadata.
- Wikipedia identifiers include **CC-BY-SA-3.0**, **CC-BY-SA-4.0** and compound declarations. Records credit Wikipedia contributors and identify the source page.
- Wikinews predominantly uses **CC-BY-2.5**, **CC-BY-4.0** and compound declarations, including local variants and other licenses. Exact identifiers remain in the records; distributions are in `data/wikinews_stats.json`.
- Reference terms: [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Consult each record for its actual declaration.

## Ethereum PL

- Repository: [ethereum/ethereum-org-website](https://github.com/ethereum/ethereum-org-website/tree/003088abda046e0efd476b4f137c5903bd06d5d1/public/content/translations/pl).
- Commit: **003088abda046e0efd476b4f137c5903bd06d5d1**.
- Scope: selected Polish topic documents under `public/content/translations/pl/`; topic selection is defined in `corpus_sources.py`.
- Records retain authors or ethereum.org contributors, the file history link, original-source metadata where available, page URL and source revision.
- Text is labeled **CC-BY-4.0**, following the default non-code terms on [ethereum.org](https://ethereum.org/terms-of-use/). An explicit different license causes the preparation script to stop for review.

## Transformations and provenance

`prepare_corpus.py` and `corpus_sources.py` remove residual wiki markup, references and media. Markdown extraction omits frontmatter, images, link URLs and fenced code while retaining prose, link text and inline code. The scripts apply a Polish-language heuristic for Ethereum pages, NFC, LF and whitespace normalization. Deduplication is exact cleaned-text hashing, not comprehensive near-duplicate detection.

Whole documents are assigned using a content hash and seed 42. A/B byte budgets are matched, trimming the final general document in A at a valid UTF-8 boundary. Preparation regenerates:

- `data/corpus_train.jsonl` and `data/corpus_test.jsonl`: full cleaned records and attribution.
- `data/ab_documents.jsonl`: shared/supplement roles, used text lengths, authors and license identifiers.
- `data/train_A.txt` and `data/train_B.txt`: serialized training text.

These generated files and raw download caches are excluded from Git. Polish text, proper names and the predefined Polish probes are intentionally retained in their original language.

## OpenAI reference tokenizers

- Implementation: [openai/tiktoken](https://github.com/openai/tiktoken), recorded version **0.13.0**.
- Existing MIT notice: [third_party/TIKTOKEN_LICENSE.txt](third_party/TIKTOKEN_LICENSE.txt), retained unchanged.
- Encoding tables: [cl100k_base](https://openaipublic.blob.core.windows.net/encodings/cl100k_base.tiktoken) and [o200k_base](https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken).
- Encoding tables are downloaded by tiktoken on first use. If both are supplied in `data/tiktoken_cache/`, the runner verifies their SHA-256 and uses that directory unless `TIKTOKEN_CACHE_DIR` is already set.

The eight experiment tokenizers live in `artifacts/`, each with `merges.json` and `vocab.json`. Their bytes are unchanged from the recorded course experiment. See [SOURCE_NOTICES.md](SOURCE_NOTICES.md) for course attribution and the English edition's source mapping.
