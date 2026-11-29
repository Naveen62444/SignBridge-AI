# SignBridge AI
## Live Sign Recognition, Translation & Learning Assistant

SignBridge AI comes from something personal in my family.

A close family member became deaf after a serious reaction to a penicillin injection when young. I was not born at the time. Later, growing up together in a joint family, I learned small pieces of sign communication. As education, employment and distance changed our lives, we relied more on texts and messages, and without regular practice I lost much of the signing I had learned.

Years later, I noticed that I sometimes became unsure when communicating with another Deaf or non-speaking person. Typing on a screen can help, but it is awkward when no device is available, when somebody is at a distance or when the two people do not share the same spoken language.

That is where SignBridge started.

## Product vision

SignBridge is intended to become a two-way communication and learning platform:

```text
LIVE SIGNING → TEXT → CHOSEN SPOKEN LANGUAGE

SPEECH / TEXT → TRANSLATION → FUTURE SIGNING AVATAR

LEARNING MODE → CAMERA OBSERVATION → FEEDBACK → REPEAT
```

The current repository is an honest first stage. It provides webcam hand tracking, an optional static-sign classifier, prediction smoothing, text assembly, translation interfaces and a practice-scoring engine. It does **not** claim to translate unrestricted sign-language conversations yet.

## Why this is harder than hand-gesture classification

Sign languages are complete natural languages, not English expressed with hand shapes. Handshape is only one component; orientation, movement, location, contact, body posture and non-manual markers such as facial expression can change meaning. There are more than 300 sign languages worldwide, so ASL, BSL and Indian Sign Language must not be mixed as though they are one universal language. <External>TensorFlow</External>'s ASL fingerspelling project makes the same distinction: fingerspelling is useful but only one part of signed language. citeturn196search12

## Current working features

- live webcam capture;
- <External>MediaPipe Hand Landmarker</External> / hand landmarks;
- 21 3D landmarks and handedness for each detected hand;
- optional trained static-sign classifier;
- stable prediction window to reduce flicker;
- recognised-token sentence builder;
- spoken-language translation interface;
- landmark similarity scoring for practice;
- humanised project story and coursework methodology;
- automated tests.

<External>MediaPipe Hand Landmarker</External> supports image, video and live-stream modes and outputs 21 hand landmarks, world coordinates and handedness. citeturn196search9turn196search10

## Datasets and credits

### British Sign Language

The <External>BSL Corpus Project</External> provides authentic BSL videos from Deaf people around the UK with written/ELAN descriptions. Open-access narrative and lexical material can be used subject to its terms; the open data are CC BY-SA 4.0 and require attribution. citeturn196search18turn196search19turn196search20

### American Sign Language

- <External>WLASL</External>: 21,083 videos, 2,000 word classes and 100+ signers, listed as CC BY 4.0. citeturn196search3turn196search4
- <External>MS-ASL</External>: around 25,000 videos, 1,000 classes and 222 signers, with research-use conditions. citeturn196search3turn196search5
- <External>How2Sign</External>: more than 80 hours of continuous multimodal ASL, with non-commercial/research licensing. citeturn196search3turn196search5
- <External>Kaggle ASL Alphabet</External>: 87,000 images across 29 static classes and GPL-2.0 licensing. It is suitable for a static alphabet baseline, not continuous translation. citeturn196search8

### Indian and other sign languages

<External>Kaggle</External> lists several Indian Sign Language datasets, including a 42,745-file collection and an ISL-CSLTR collection with more than 21,000 files, but each dataset's exact vocabulary, signer diversity, provenance and licence must be checked before use. citeturn196search6turn196search7

See `docs/DATASETS.md` before downloading or combining data.

## Translation and avatar research

The European <External>SignON</External> project developed an open framework for translation between sign video, audio and text across several European signed and spoken languages. Its work demonstrates why a serious system needs Deaf-community involvement, sign linguistics, recognition, translation and quality estimation rather than only image classification. citeturn196search16turn196search17

The future avatar direction can research the open <External>SignON Realizer</External>, which converts BML instructions for manual and non-manual features into animated signing behaviour. Its repository is now described as a legacy archive and points to successor work, so its licence/current status must be reviewed before integration. citeturn196search15

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
streamlit run app.py
```

A trained model is optional. Put it at:

```text
models/static_sign_classifier.joblib
```

Without a model, the webcam can still draw landmarks, but it will not invent sign labels.

## Model-training format

The starter training script expects:

```text
label
signer_id
f_0 ... f_63
```

The split is grouped by `signer_id` so the same person does not appear in both training and test sets. This is more realistic than randomly splitting frames from the same signers.

```bash
python scripts/train_static_classifier.py \
  --csv data/processed/static_landmarks.csv \
  --output models/static_sign_classifier.joblib
```

## Roadmap

- [x] Webcam hand landmarks
- [x] Static-sign model interface
- [x] Prediction smoothing
- [x] Text assembly
- [x] Translation interface
- [x] Learner similarity scoring
- [x] Signer-independent training split
- [x] Streamlit prototype and tests
- [ ] Select one initial language with community input
- [ ] Build reviewed vocabulary and data card
- [ ] Add body pose and facial/non-manual features
- [ ] Train temporal isolated-word model
- [ ] Add continuous sign segmentation
- [ ] Train sign-to-gloss and gloss-to-text translation
- [ ] Add speech-to-text
- [ ] Add secure conversation history controls
- [ ] Add multilingual spoken-text translation
- [ ] Research reviewed signing-avatar output
- [ ] Build Duolingo-style lesson paths
- [ ] Add signer feedback and corrections
- [ ] Evaluate with Deaf/signing participants
- [ ] Deploy mobile/edge prototype

## Privacy and limitations

- Camera processing should default to local/on-device operation.
- Video must not be stored without clear consent.
- Predictions can be wrong and confidence must be shown.
- Different regions and communities use different signs.
- A static hand classifier cannot understand complete signed sentences.
- The project should be developed with Deaf and fluent-signing contributors, not merely for them.
- SignBridge is an accessibility research project, not a replacement for qualified interpreters in medical, legal or emergency situations.

## Author

**Naveen Pilla**  
Graduate Software Engineer & AI Engineer

- [GitHub](https://github.com/Naveen62444)
- [LinkedIn](https://www.linkedin.com/in/naveenpillauk/)
