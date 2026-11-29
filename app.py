from __future__ import annotations
import cv2,streamlit as st
from signbridge.recognizer import LiveRecognizer
from signbridge.smoothing import PredictionSmoother
from signbridge.translation import translate_text,LANGUAGES
st.set_page_config(page_title="SignBridge AI",page_icon="🤟",layout="wide")
st.title("SignBridge AI");st.subheader("Live Sign Recognition, Translation & Learning Assistant")
st.write("Use a webcam to recognise supported signs, build readable text and practise handshapes with immediate feedback.")
st.info("This research prototype does not yet translate unrestricted sign-language conversations. Sign languages have their own grammar and use hands, movement, body posture and non-manual features such as facial expression.")
page=st.sidebar.radio("Mode",["Live recognition","Conversation bridge","Practice lessons","Project story"])
if page in {"Live recognition","Conversation bridge"}:
    target=st.selectbox("Display language",list(LANGUAGES));run=st.toggle("Start camera",False);frame_box=st.empty();text_box=st.empty();sentence=[]
    if run:
        cap=cv2.VideoCapture(0);recognizer=LiveRecognizer();smooth=PredictionSmoother();last=None
        while run and cap.isOpened():
            ok,frame=cap.read()
            if not ok:st.error("Camera frame could not be read.");break
            frame,preds=recognizer.process(frame)
            for label,conf in preds:
                stable=smooth.update(label,conf)
                if stable and stable!=last:sentence.append(stable);last=stable
                cv2.putText(frame,f"{label} {conf:.0%}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,1,(60,220,120),2)
            frame_box.image(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB),channels="RGB")
            text=" ".join(sentence);text_box.success(translate_text(text,target))
        cap.release();recognizer.close()
elif page=="Practice lessons":
    st.header("Practice lessons")
    st.write("The lesson engine compares learner landmarks with reviewed reference samples. The GitHub starter includes the scoring logic; reference clips must come from the selected sign language and be reviewed by fluent signers/teachers.")
    st.progress(.0,text="Lesson 1: camera positioning")
    st.markdown("1. Keep the upper body and both hands visible.\n2. Use even lighting.\n3. Copy the reference sign slowly.\n4. Repeat after feedback.")
else:
    st.header("Why I started SignBridge AI")
    st.write("The project comes from my childhood and my family. A close family member became deaf after a serious reaction to a penicillin injection when young. Growing up in a joint family, I learned small pieces of sign communication. Later, work, education and distance separated us, and without regular practice I forgot much of what I had learned.")
    st.write("Years later, I noticed that I sometimes became unsure when communicating with another Deaf or non-speaking person, especially when typing on a phone was awkward or when the person was at a distance. That made me think about a two-way communication tool: sign to text, text or speech into another spoken language, and eventually speech/text into an animated signing character.")
    st.write("The other half of the idea is learning. SignBridge should eventually teach signs step by step, watch the learner's hands and movement, and provide immediate, respectful correction like a language-learning app.")
