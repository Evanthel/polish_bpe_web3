# Polish BPE for Web3

A controlled experiment in how training data changes tokenization: replace **4.14% of a Polish corpus** with Ethereum documentation, keep the byte budget and BPE algorithm fixed, and measure the trade-off on held-out documents.

| At vocabulary 4096 | Result for domain-adapted B vs general A |
|---|---:|
| Ethereum token count | **5.40% lower**; 95% CI 4.50–6.30% |
| General-text token count | **1.09% higher** |
| Mean extra cost of non-reference casing | **+0.33 tokens**; 95% CI 0.065–0.624 |

![Fertility by vocabulary size and source; lower is better.](report_assets/fertility.png)

[Read the report](REPORT.md) · [Experiment protocol](EXPERIMENT_PLAN.md) · [Data sources](DATA_SOURCES.md) · [Source attribution](SOURCE_NOTICES.md) · [Recorded results](results/evaluation/evaluation.json)

## Origin and scope

This standalone portfolio project grew out of the **Fabryka AI / Slayer tokenizer workshop**, using the byte-level BPE exercises as its starting point. The course materials are credited to **Kacper Wikieł**; the [course repository](https://github.com/slayerlabs/tokenizer) documents the workshop and submission format.

The BPE core follows that workshop foundation. The project extends it with a controlled **general-Polish vs Polish/Web3 A/B experiment**: versioned corpus preparation, equal byte budgets, four vocabulary sizes, two predefined hypotheses, paired bootstrap intervals, OpenAI tokenizer baselines, saved artifacts and reproducibility tests. It was first prepared as a [course submission](https://github.com/Evanthel/tokenizer/tree/5c9f80f4ee05033e7e9ccdc1b0a88d804cb96a48/piotr_obiegly).

## Try a saved tokenizer

Use **Python 3.13**, from the project directory. This check uses only the standard library and does not download data:

```bash
python run_experiment.py --check
```

```python
from working import load_tokenizer, encode, decode

merges, vocab = load_tokenizer("artifacts/B_4096")
text = "Ethereum i polska dokumentacja Web3."
ids = encode(text, merges)
assert decode(ids, vocab) == text
print(ids)
```

## Reproduce the evaluation

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-all.txt
python run_experiment.py --prepare
```

`--prepare` downloads and cleans the versioned corpora, reconstructs the frozen A/B inputs and evaluates the included tokenizers. Internet access and additional disk space are required. OpenAI encoding tables are downloaded by tiktoken on first use; no API key is needed. The corpora and download caches are excluded from Git.

With the corpora already prepared:

```bash
python run_experiment.py
```

| Task | Command |
|---|---|
| Check all eight saved tokenizers | `python run_experiment.py --check` |
| Train again and evaluate | `python run_experiment.py --retrain` |
| Rebuild data, train again and evaluate | `python run_experiment.py --prepare --retrain` |
| Re-evaluate only the OpenAI baselines | `python run_experiment.py --baselines-only` |
| Run the small workflow tests | `python -m unittest discover -s tests -v` |

Retraining explicitly replaces artifacts. The original A/B runs took **5.18 h** and **4.88 h** according to the author's log. The reference training loop does not show progress. Smaller vocabularies are merge prefixes of the 4096-token runs, so they do not require separate training.

## What is included

- **Core and workflow:** `working.py`, `train_ab.py`, `run_experiment.py`.
- **Data and evaluation:** `prepare_corpus.py`, `corpus_sources.py`, `prepare_ab.py`, `evaluate_bpe.py`.
- **Eight tokenizers:** A/B × 512, 1024, 2048 and 4096, each with merges and vocabulary JSON.
- **Evidence:** configuration, small data manifests, document-level counts, term-level casing results, bootstrap intervals and figures.
- **Provenance:** original run metadata and a documented comments-only English translation of the core, in `provenance/`.

## Interpretation and authorship

The held-out set contains **1,285 documents**, including only **23 Ethereum documents**. Casing probes are synthetic. These results measure tokenization efficiency, not language-model quality; the [report](REPORT.md) explains the limits and the costs of specialization. Documentation, CLI messages and generated summaries are in English. Polish corpus text and Polish test probes intentionally retain their original language.

**Author: Piotr Obiegły** · [LinkedIn](https://www.linkedin.com/in/piotr-obiegly/)

The author estimates that the original workshop-based BPE core was written **about 95% manually**. Corpus preparation, protocol refinement, evaluation, validation, visualization, documentation and this portfolio edition received **substantial AI assistance**. This estimate concerns the core, not the whole repository. Existing source attributions and third-party notices are retained in [SOURCE_NOTICES.md](SOURCE_NOTICES.md).
