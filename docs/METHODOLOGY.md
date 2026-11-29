# Coursework-style methodology

## Problem
Communication can become difficult when a signer and non-signer do not share a sign language, a spoken language or a convenient typing device. Existing alphabet classifiers solve only a small part of this problem.

## Objectives
1. Build a live webcam pipeline.
2. Detect 21 landmarks for each hand.
3. Establish an isolated static-sign baseline.
4. Add temporal models for dynamic signs.
5. Build sign-to-text and text-translation layers.
6. Develop practice lessons with reviewed reference samples.
7. Involve fluent signers/Deaf community reviewers in vocabulary, UX and evaluation.

## Architecture
```text
camera → hand/pose/face landmarks → temporal sign model
→ gloss sequence → sign-language-aware translation → readable text
```

Learner mode:
```text
reviewed reference sign + learner landmarks
→ spatial/temporal comparison → specific correction → repeat
```

## Evaluation
- signer-independent train/test split;
- macro F1 and per-class recall for isolated recognition;
- word error rate for sequence recognition;
- BLEU/ROUGE only as supplementary translation metrics;
- latency and stability under distance, lighting and occlusion;
- usability evaluation with Deaf/signing participants;
- separate results by language, signer and camera conditions.

## Limitations
A hand-only alphabet model is not a universal sign translator. Continuous signing needs movement, two-hand coordination, body posture, facial/non-manual markers, segmentation and sign-language grammar. Translation output can be wrong and must show uncertainty.
