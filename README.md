# SignBridge AI
## Live Sign Recognition, Translation & Learning Assistant

## Why I started this project

SignBridge AI is probably the most personal project I have worked on.

The idea goes back much further than my MSc, my interest in AI, or even learning Python.

Growing up, I lived in a joint family with my parents, relatives and cousins. One of my older cousins had been deaf from a very young age following a serious medical event that happened before I was born.

Because we lived together, communication did not feel unusual to me. I picked up small pieces of sign communication naturally from being around family. I was never fluent, but I knew enough to understand some signs and communicate in simple ways.

Life changed as we grew older.

Education, work and distance meant we were no longer living together. My cousin eventually moved to Hyderabad, and like many families in the 2000s, we started relying more on SMS and text messages to stay in contact.

Without regular practice, I slowly forgot much of the signing I had learned. I did not really think about that for years.

Later in life, I found myself in situations where I wanted to communicate with a Deaf or non-speaking person and realised how uncertain it can feel when two people do not share the same communication method.

Of course, I could take out a phone and type. But that made me think:

**What if there is no convenient screen between us?**

**What if the person is standing some distance away?**

**What if we do not share the same spoken language?**

**What if I want to communicate naturally instead of constantly passing a phone backwards and forwards?**

And, personally, what if technology could help me learn again some of what I had forgotten?

That question became the beginning of SignBridge AI.

I started wondering whether the computer-vision tools I was learning could help reduce that communication gap. Not by pretending AI can replace sign language, interpreters or the Deaf community, but by creating another communication tool for situations where two people do not share the same language.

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

## What I want to learn while building it

SignBridge is not only about getting a high machine-learning accuracy score for me.

I want the project to push me further into computer vision, temporal deep learning, accessibility-focused software design, real-time inference, multilingual NLP, privacy-aware architecture and human-computer interaction.

Most importantly, I want to learn how to build technology **with the people who would actually use it**, rather than assuming I understand their needs from the outside. My personal experience is the reason I care about this problem, but it does not make me an expert in Deaf culture or sign linguistics.

Future vocabulary, lesson design, translation quality and user experience should therefore be reviewed with Deaf sign-language users, fluent signers, teachers and interpreters.

## Privacy, trust and uncertainty

A live camera application can process hands, faces and body movement, so privacy cannot be an afterthought.

My preferred direction is local/on-device processing wherever practical. Video should not be stored automatically. If recording is ever required for learning or research, the user should understand what is being recorded, why it is needed, where it is stored and how it can be deleted.

The model should also be honest when it does not know. I would rather display:

```text
I am not confident enough to translate this sign.
Please try again.
```

than confidently show the wrong message.

SignBridge is an accessibility research project. It is not intended to replace qualified interpreters for medical treatment, legal proceedings, emergency communication or other high-consequence situations.

The goal is simpler: make everyday communication and learning a little easier while I continue to improve the underlying technology responsibly.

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
