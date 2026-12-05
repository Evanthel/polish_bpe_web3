# Automated BPE evaluation summary

For the final interpretation and authorship, see ../../REPORT.md.

Original evaluation timestamp (UTC): 2026-12-05T11:46:47.420656+00:00

A uses Wikipedia and Wikinews. B replaces about 4.14% of the input-byte budget with Polish Ethereum documentation.

## Primary results: vocabulary 4096

- H1: supports the hypothesis. B reduces Ethereum fertility by 5.404%; 95% CI [4.503%, 6.297%].
- H2: supports the hypothesis. Mean casing penalty B minus A: 0.333 tokens; 95% CI [0.065, 0.624].

## Fertility and compression

Fertility = total tokens / total whitespace-separated words. Compression = total UTF-8 bytes / total tokens. Documents are encoded separately, without special tokens or chat formatting.

| Tokenizer | Vocabulary | Source | Documents | Fertility | Bytes/token |
|---|---:|---|---:|---:|---:|
| A_512 | 512 | ethereum | 23 | 4.3376 | 1.8594 |
| A_512 | 512 | wikipedia | 380 | 4.3911 | 1.7822 |
| A_512 | 512 | wikinews | 882 | 4.1434 | 1.8630 |
| A_512 | 512 | general | 1262 | 4.2665 | 1.8217 |
| A_512 | 512 | all | 1285 | 4.2741 | 1.8258 |
| A_1024 | 1024 | ethereum | 23 | 3.5580 | 2.2668 |
| A_1024 | 1024 | wikipedia | 380 | 3.5924 | 2.1785 |
| A_1024 | 1024 | wikinews | 882 | 3.3549 | 2.3009 |
| A_1024 | 1024 | general | 1262 | 3.4729 | 2.2380 |
| A_1024 | 1024 | all | 1285 | 3.4820 | 2.2411 |
| A_2048 | 2048 | ethereum | 23 | 3.0664 | 2.6302 |
| A_2048 | 2048 | wikipedia | 380 | 3.0444 | 2.5706 |
| A_2048 | 2048 | wikinews | 882 | 2.8235 | 2.7339 |
| A_2048 | 2048 | general | 1262 | 2.9332 | 2.6497 |
| A_2048 | 2048 | all | 1285 | 2.9475 | 2.6475 |
| A_4096 | 4096 | ethereum | 23 | 2.6866 | 3.0020 |
| A_4096 | 4096 | wikipedia | 380 | 2.6153 | 2.9924 |
| A_4096 | 4096 | wikinews | 882 | 2.3935 | 3.2250 |
| A_4096 | 4096 | general | 1262 | 2.5037 | 3.1043 |
| A_4096 | 4096 | all | 1285 | 2.5233 | 3.0926 |
| B_512 | 512 | ethereum | 23 | 4.2943 | 1.8781 |
| B_512 | 512 | wikipedia | 380 | 4.4059 | 1.7762 |
| B_512 | 512 | wikinews | 882 | 4.1583 | 1.8563 |
| B_512 | 512 | general | 1262 | 4.2813 | 1.8154 |
| B_512 | 512 | all | 1285 | 4.2827 | 1.8221 |
| B_1024 | 1024 | ethereum | 23 | 3.5438 | 2.2759 |
| B_1024 | 1024 | wikipedia | 380 | 3.6168 | 2.1637 |
| B_1024 | 1024 | wikinews | 882 | 3.3716 | 2.2895 |
| B_1024 | 1024 | general | 1262 | 3.4934 | 2.2248 |
| B_1024 | 1024 | all | 1285 | 3.4988 | 2.2303 |
| B_2048 | 2048 | ethereum | 23 | 2.9890 | 2.6983 |
| B_2048 | 2048 | wikipedia | 380 | 3.0637 | 2.5544 |
| B_2048 | 2048 | wikinews | 882 | 2.8439 | 2.7143 |
| B_2048 | 2048 | general | 1262 | 2.9531 | 2.6319 |
| B_2048 | 2048 | all | 1285 | 2.9570 | 2.6391 |
| B_4096 | 4096 | ethereum | 23 | 2.5414 | 3.1735 |
| B_4096 | 4096 | wikipedia | 380 | 2.6432 | 2.9608 |
| B_4096 | 4096 | wikinews | 882 | 2.4203 | 3.1894 |
| B_4096 | 4096 | general | 1262 | 2.5310 | 3.0708 |
| B_4096 | 4096 | all | 1285 | 2.5321 | 3.0818 |
| cl100k_base | 100277 | ethereum | 23 | 2.6690 | 3.0218 |
| cl100k_base | 100277 | wikipedia | 380 | 2.9265 | 2.6742 |
| cl100k_base | 100277 | wikinews | 882 | 2.7320 | 2.8255 |
| cl100k_base | 100277 | general | 1262 | 2.8286 | 2.7477 |
| cl100k_base | 100277 | all | 1285 | 2.8115 | 2.7756 |
| o200k_base | 200019 | ethereum | 23 | 2.2815 | 3.5350 |
| o200k_base | 200019 | wikipedia | 380 | 2.5929 | 3.0182 |
| o200k_base | 200019 | wikinews | 882 | 2.3701 | 3.2569 |
| o200k_base | 200019 | general | 1262 | 2.4808 | 3.1330 |
| o200k_base | 200019 | all | 1285 | 2.4594 | 3.1729 |

General combines Wikipedia and Wikinews; all combines all three sources. These are aggregate views, not independent datasets.

## A/B relative fertility improvement

Positive values mean fewer tokens in B. Only Ethereum at 4096 is the primary H1 test; the other cells are descriptive.

| Vocabulary | Source | Improvement (%) | 95% CI (%) |
|---:|---|---:|---|
| 512 | ethereum | 0.999 | [0.722, 1.211] |
| 512 | wikipedia | -0.338 | [-0.459, -0.211] |
| 512 | wikinews | -0.359 | [-0.442, -0.282] |
| 512 | general | -0.348 | [-0.422, -0.274] |
| 512 | all | -0.202 | [-0.302, -0.098] |
| 1024 | ethereum | 0.398 | [0.010, 0.768] |
| 1024 | wikipedia | -0.680 | [-0.804, -0.539] |
| 1024 | wikinews | -0.497 | [-0.610, -0.388] |
| 1024 | general | -0.591 | [-0.679, -0.502] |
| 1024 | all | -0.483 | [-0.586, -0.378] |
| 2048 | ethereum | 2.524 | [2.029, 3.031] |
| 2048 | wikipedia | -0.636 | [-0.841, -0.461] |
| 2048 | wikinews | -0.724 | [-0.840, -0.609] |
| 2048 | general | -0.678 | [-0.794, -0.568] |
| 2048 | all | -0.321 | [-0.505, -0.130] |
| 4096 | ethereum | 5.404 | [4.503, 6.297] |
| 4096 | wikipedia | -1.067 | [-1.370, -0.697] |
| 4096 | wikinews | -1.118 | [-1.257, -0.974] |
| 4096 | general | -1.091 | [-1.283, -0.872] |
| 4096 | all | -0.350 | [-0.734, 0.058] |

## Casing experiment

31 predefined ASCII terms, three fixed Polish contexts, unique non-reference casing variants. Average within terms, then weight terms equally.

| Vocabulary | Penalty A | Penalty B | B minus A | 95% CI | Verdict |
|---:|---:|---:|---:|---|---|
| 512 | -0.0878 | -0.0394 | 0.0484 | [0.0000, 0.1129] | inconclusive |
| 1024 | 0.0269 | 0.0591 | 0.0323 | [-0.0484, 0.1129] | inconclusive |
| 2048 | 0.3190 | 0.2401 | -0.0789 | [-0.3280, 0.2222] | inconclusive |
| 4096 | 0.1935 | 0.5269 | 0.3333 | [0.0645, 0.6237] | supports the hypothesis |

## External baselines

- cl100k_base: complete.
- o200k_base: complete.

OpenAI tokenizers have different training data, pretokenization and much larger vocabularies. This is a compression reference, not a controlled comparison of tokenizer training methods.

## Validation and limits

- Exact reference-encoder comparisons: 3008.
- Every held-out document round-trips exactly for every A/B tokenizer.
- Input checksums, vocabulary IDs and merge prefixes are checked.
- Paired percentile bootstrap: 2000 replicates, seed 42, 95% intervals. Resample documents for H1 and terms for H2.
- Ethereum has only 23 held-out documents; the casing test is synthetic. Near-duplicate removal is incomplete.
- Encoding times also include decoding and round-trip checks; they are not pure speed benchmarks.

## Files

See evaluation.json for configuration, provenance and complete results; CSV files contain document-level counts, term-level effects and token-length histograms.

Regenerate with `python evaluate_bpe.py` after preparing the corpora. The final edited report at the project root is maintained separately.
