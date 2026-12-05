# Polish BPE: the benefits and costs of Web3 specialization

**A/B experiment · 5 December 2026**

Replacing about 4.14% of the training input with Polish Ethereum documentation reduced token counts on unseen Ethereum documents by **5.40%** at vocabulary 4096. General texts required **1.09% more tokens**. The domain-adapted tokenizer also increased the mean extra token cost of non-reference casing by **0.33 tokens**. Both predefined hypotheses are supported under the recorded protocol; the findings concern tokenization efficiency, not language-model performance.

## Data and controls

The declared domain is edited Polish encyclopedic prose, news and Ethereum/Web3 documentation. Wikipedia and Wikinews come from [SlayerLab/polish-dynaword v0.2.6](https://huggingface.co/datasets/SlayerLab/polish-dynaword/tree/v0.2.6). Ethereum documents come from [the Polish ethereum.org content](https://github.com/ethereum/ethereum-org-website/tree/003088abda046e0efd476b4f137c5903bd06d5d1/public/content/translations/pl), commit `003088abda046e0efd476b4f137c5903bd06d5d1`. Source credits, license identifiers and transformations are documented in [DATA_SOURCES.md](DATA_SOURCES.md).

| Source | Training text A, MB | Training text B, MB | Held-out documents |
|---|---:|---:|---:|
| Wikipedia | 34.964 | 33.623 | 380 |
| Wikinews | 19.974 | 19.044 | 882 |
| Ethereum | 0 | 2.274 | 23 |

MB means 1,000,000 bytes. Both serialized training inputs contain **54,998,923 UTF-8 bytes**, including document separators, and more than 50 MB of document text. Their shared core contains **28,811 complete documents**. A adds more general text; B substitutes 192 Ethereum documents without repetition. The final document in A is trimmed at a valid UTF-8 boundary to match the byte budgets.

Cleaning removes residual wiki markup, references and media. Markdown extraction retains prose and inline terms while skipping frontmatter, images, link URLs and fenced code. Text is normalized to NFC and LF with consistent whitespace. Six Wikipedia and 19 Wikinews documents with unresolved markup were dropped. Exact cleaned-text deduplication found no duplicates in the collected sample; near-duplicates were not comprehensively removed.

Whole documents are assigned by a content hash with seed 42, then collected up to the source-specific budgets. The test contains **1,285 documents / 2,250,489 text bytes**. IDs and exact full texts were checked for overlap with training. The algorithm, shared core and byte budget are fixed between A and B. General sources may themselves discuss blockchain.

**Prediction before training:** Ethereum material should shorten unseen domain texts (H1) and increase the relative advantage of predefined reference casing in Web3 terms (H2).

## Vocabulary sizes and metrics

The reference byte-level BPE starts with 256 byte tokens. Each variant is trained once to 4096 tokens; vocabularies 512, 1024 and 2048 use prefixes of the same merge sequence. This range was fixed after runtime-only benchmarks and before quality evaluation. The original training logs report **5.18 h for A** and **4.88 h for B**.

Fertility is **total tokens / total whitespace-separated words** (`str.split()`). Compression is **total UTF-8 bytes / total tokens**. Documents are encoded separately without special tokens or chat formatting. Ratios of totals are used rather than unweighted averages of document-level ratios.

| Vocabulary | Fertility A | Fertility B | Bytes/token A | Bytes/token B |
|---:|---:|---:|---:|---:|
| 512 | 4.274 | 4.283 | 1.826 | 1.822 |
| 1024 | 3.482 | 3.499 | 2.241 | 2.230 |
| 2048 | 2.947 | 2.957 | 2.648 | 2.639 |
| 4096 | 2.523 | 2.532 | 3.093 | 3.082 |

*All 1,285 held-out documents. Lower fertility and higher bytes/token mean shorter sequences for identical text.*

![Fertility by vocabulary size and source.](report_assets/fertility.png)

![Vocabulary token lengths in bytes for all eight tokenizers.](report_assets/token_lengths.png)

The most common vocabulary token length at 4096 is three bytes in both variants. A token need not be a word or a standalone valid UTF-8 character. Every complete held-out document round-trips exactly for every tokenizer.

## H1: does Ethereum training material help unseen Web3 text?

**Hypothesis:** B has lower fertility than A on held-out Ethereum documents.

**Method:** The primary comparison is fixed at 4096 tokens. Relative improvement is `100 × (F_A − F_B) / F_A`. A paired percentile bootstrap resamples documents with replacement: 2,000 replicates, seed 42, 95% interval. A and B always receive the same sampled documents.

**Result:** On the 23 Ethereum documents, A produces **83,037 tokens**, B **78,550**: a **5.40% reduction**, 95% CI **[4.50%, 6.30%]**. Improvements at 512, 1024 and 2048 are 1.00%, 0.40% and 2.52%, respectively, so the domain benefit is not monotonic over the full range.

At 4096, B produces **1.07% more tokens on Wikipedia** and **1.12% more on Wikinews**, or 1.09% more across the two. On the combined test, B produces 0.35% more tokens; the relative-improvement interval **[−0.73%, 0.06%]** includes zero.

**Conclusion:** H1 is supported for this source and test. Specialization improves domain compression at a measurable general-text cost. A useful next test would use independent Polish Web3 material outside ethereum.org to check transfer beyond the original documentation style.

## H2: does specialization increase casing sensitivity?

**Hypothesis:** B gives a larger token-count advantage to predefined reference casing.

**Method:** Freeze 31 ASCII terms and three Polish sentence contexts before training. Generate unique reference, lower-, upper- and title-case spellings. The penalty is the full-sentence token count for a non-reference variant minus that for the reference. Average across variants and contexts within each term, then weight terms equally. Use 2,000 paired bootstrap resamples of terms, seed 42.

**Result:** At 4096, mean penalties are **0.194 tokens in A** and **0.527 in B**. B minus A is **+0.333 tokens**, 95% CI **[0.065, 0.624]**. The three smaller vocabularies have intervals including zero. Effects vary by term: the penalty difference for `Ethereum` is +3 tokens; for `DeFi` and `NFT`, zero. These examples illustrate the result; all 31 terms enter the primary estimate.

**Conclusion:** H2 is supported for this fixed synthetic test at 4096. The result is consistent with favorable merges for frequently seen reference spellings, but does not isolate that mechanism or imply that every non-reference spelling is more expensive. A separate experiment could control the training frequencies of each spelling.

## OpenAI reference tokenizers

The same held-out documents are encoded using `tiktoken 0.13.0`, `encode_ordinary`, without BOS/EOS or chat overhead.

| Tokenizer | Ethereum fertility | General-text fertility |
|---|---:|---:|
| A, 4096 | 2.687 | 2.504 |
| B, 4096 | 2.541 | 2.531 |
| cl100k_base | 2.669 | 2.829 |
| o200k_base | 2.282 | 2.481 |

On Ethereum, B uses **4.78% fewer tokens than cl100k_base** and **11.39% more than o200k_base**. Different training data, pretokenization and substantially larger vocabularies make these compression references, rather than a controlled comparison of training methods.

## Validation and limitations

The recorded evaluation checked checksums, vocabulary IDs, merge dependencies, prefix consistency, train/test separation and lossless round-trips. The faster evaluation encoder matched `working.encode` in **3,008 exact sequence comparisons**, including all casing probes and randomized small models.

The main limits are **23 Ethereum test documents**, one domain source, edited rather than conversational general text, incomplete near-duplicate removal and a synthetic casing test. Bootstrap intervals do not remove these limits. Tests at 4096 are primary; the other sizes and source comparisons are descriptive, without multiple-comparison correction. No larger-vocabulary optimum or language-model quality was measured.

Original run metadata is preserved in `provenance/original_run/`. The English edition changes presentation and messages; the core's executable AST and every tokenizer artifact are unchanged. See [SOURCE_NOTICES.md](SOURCE_NOTICES.md). Reproduction commands are in the [README](README.md); detailed counts and intervals are in `results/evaluation/`.

---

**Author: Piotr Obiegły** · [LinkedIn](https://www.linkedin.com/in/piotr-obiegly/)

**Authorship and AI assistance.** The original BPE core in `working.py` was written approximately **95% manually**, following the course exercises, according to the author's own estimate. Corpus preparation, protocol refinement, evaluation, validation, plots, reporting and the English portfolio edition received **substantial AI assistance**. The estimate applies to the core, not to the entire project. Course and third-party credits are retained in [SOURCE_NOTICES.md](SOURCE_NOTICES.md).
