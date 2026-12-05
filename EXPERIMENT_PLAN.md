# Protocol: general Polish vs Polish/Web3 BPE

This is an English rendering of the protocol originally recorded on **4 December 2026** in the course project, before quality evaluation. The portfolio translation was prepared after the recorded runs. The [original snapshot](https://github.com/Evanthel/tokenizer/blob/5c9f80f4ee05033e7e9ccdc1b0a88d804cb96a48/piotr_obiegly/EXPERIMENT_PLAN.md) and its SHA-256 are referenced in `provenance/source_mapping.json`. The hypotheses, input budgets, sizes and decision rules are unchanged.

## Controlled A/B design

- **A:** Wikipedia and Wikinews. **B:** the same shared general-text core, with the final general-text supplement replaced by Ethereum documentation.
- Match serialized UTF-8 input bytes at approximately 55 MB per variant; exclude metadata from that budget. Match within three bytes if UTF-8 end trimming is needed. Never duplicate Ethereum documents to increase their domain weight.
- Keep whole test documents outside training. Remove exact cleaned-text duplicates and check IDs and full-text hashes; do not claim comprehensive near-duplicate removal.
- Keep the BPE implementation, tie-breaking, document handling and vocabulary size the same across A/B. Use seed 42 for randomized preparation and bootstrap.
- Freeze vocabulary sizes **512, 1024, 2048, 4096**, including 256 byte tokens. Train once per variant to 4096 and take merge prefixes for the smaller sizes. The reference `working.train_bpe` remains deliberately simple.
- Fix **4096 as the primary H1/H2 comparison** and report every other size, regardless of the direction of the findings.

The original provisional 1,000–16,000 range was reduced after runtime-only measurements, before inspecting test quality. The frozen execution configuration is `experiment_config.json`.

### Prepared inputs

Each serialized input has **54,998,923 bytes**. The shared core contains **28,811 complete documents / 52,724,489 serialized bytes**. The final supplement contributes 2,274,432 bytes in each variant: more general text in A, or 192 full Ethereum documents in B. One final document in A is trimmed at a valid UTF-8 boundary. There are 30,155 documents in A and 29,003 in B. Both contain more than 54.9 MB of document text without separators.

Byte budget, rather than document or word count, is controlled. General sources may themselves contain blockchain content. `data/ab_manifest.json` records the selection and checksums; full per-document provenance is regenerated locally in `data/ab_documents.jsonl`.

## H1: domain adaptation

**Question:** Does adding Ethereum documentation reduce the number of tokens required for unseen Polish Web3 documents?

**Prediction:** B has lower fertility than A on held-out Ethereum documents.

1. Encode identical complete test documents with both tokenizers.
2. Define words operationally with `text.split()`.
3. Compute fertility as total tokens / total words; compute compression as total UTF-8 bytes / total tokens.
4. Report `100 × (F_A − F_B) / F_A`; positive means improvement in B.
5. Report Wikipedia and Wikinews separately to show specialization costs.
6. Use **2,000 paired document-bootstrap replicates**, seed 42, and a 95% percentile interval within each source.

Support H1 only if the Ethereum improvement at 4096 and its whole interval are positive. An interval containing zero is inconclusive; a wholly negative interval indicates the opposite effect. A small domain test limits generalization regardless of the estimate.

## H2: casing sensitivity

**Question:** Does Ethereum material change the relative cost of case variants in Web3 terminology?

**Prediction:** B increases the mean penalty for non-reference casing compared with A.

1. Freeze terms and contexts in `data/case_probes.json` before training.
2. Use ASCII terms so case changes preserve UTF-8 byte length. Deduplicate identical reference/lower/upper/title spellings.
3. Count tokens for the entire Polish sentence containing the term, retaining context and spaces.
4. Define the penalty as non-reference sentence token count minus reference sentence token count; allow zero and negative values. Exclude the reference spelling from the penalty average.
5. Average contexts and unique non-reference variants within each term, then give terms equal weight.
6. Estimate mean penalty B minus A at 4096. Use **2,000 paired term-bootstrap replicates**, seed 42, with a 95% percentile interval.

A positive effect with a wholly positive interval supports H2. Zero and negative findings are also reportable outcomes. These are synthetic probes, distinct from the natural held-out documents in H1.

## Other recorded outputs

Report fertility, bytes/token and vocabulary token-length histograms for all four sizes; compare `cl100k_base` and `o200k_base` on the same documents. Save merges and vocabularies. Check exact text reconstruction even when individual tokens are invalid standalone UTF-8. Treat training runtime separately from evaluation quality and encoding speed.

The initial five-merge benchmark on full inputs took 47.171 s for A and 47.088 s for B. This was a runtime pilot, not a quality result. Its constant-initial-speed extrapolation was about ten hours per variant at 4096; the later observed training logs were 5.18 h and 4.88 h. Raw benchmark records are retained in `results/` and `provenance/original_run/`.
