"""MediaPipe live hand landmarks + optional scikit-learn classifier."""
from __future__ import annotations
from pathlib import Path
import joblib,cv2,numpy as np
import mediapipe as mp
from .landmarks import normalise_landmarks,handed_feature

class LiveRecognizer:
    def __init__(self,model_path="models/static_sign_classifier.joblib",min_detection=.6):
        self.model=joblib.load(model_path) if Path(model_path).exists() else None
        self.mp_hands=mp.solutions.hands;self.drawer=mp.solutions.drawing_utils
        self.hands=self.mp_hands.Hands(model_complexity=1,max_num_hands=2,min_detection_confidence=min_detection,min_tracking_confidence=.6)
    def process(self,frame):
        rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB);result=self.hands.process(rgb);predictions=[]
        if not result.multi_hand_landmarks:return frame,predictions
        handed=result.multi_handedness or []
        for i,hand in enumerate(result.multi_hand_landmarks):
            self.drawer.draw_landmarks(frame,hand,self.mp_hands.HAND_CONNECTIONS)
            label=handed[i].classification[0].label if i<len(handed) else "Right"
            feature=np.concatenate([normalise_landmarks([[p.x,p.y,p.z] for p in hand.landmark]),[handed_feature(label)]])
            if self.model is not None:
                probs=self.model.predict_proba([feature])[0];idx=int(np.argmax(probs));predictions.append((str(self.model.classes_[idx]),float(probs[idx])))
        return frame,predictions
    def close(self):self.hands.close()
