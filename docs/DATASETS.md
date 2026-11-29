# Dataset strategy

SignBridge must name the sign language explicitly. ASL, BSL, Indian Sign Language, Telugu and spoken English are not interchangeable.

## Good research sources

- **BSL Corpus Project**: authentic BSL video from Deaf signers in the UK, with annotations. Open-access narrative and lexical data use CC BY-SA 4.0 conditions and require attribution/share-alike compliance.
- **WLASL**: 21,083 videos, 2,000 word-level ASL classes and 100+ signers; CC BY 4.0 according to the dataset catalog.
- **MS-ASL**: approximately 25,000 videos, 1,000 ASL classes and 222 signers; research-use conditions.
- **How2Sign**: 80+ hours of continuous multimodal ASL; CC BY-NC 4.0/research conditions.
- **Kaggle ASL Alphabet**: 87,000 static images across 29 classes; GPL-2.0. Useful only for alphabet/static-sign experiments, not sentence translation.
- **Kaggle Indian Sign Language datasets**: useful for experiments, but provenance, signer diversity, vocabulary and licence must be checked on the exact dataset page before use.

Do not combine sign languages into one label space. Store `sign_language`, `gloss`, `signer_id`, region/dialect, consent/licence and source for every sample.
