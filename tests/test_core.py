import numpy as np
from signbridge.landmarks import normalise_landmarks
from signbridge.smoothing import PredictionSmoother
from signbridge.learning import similarity,feedback
from signbridge.translation import translate_text
def test_landmarks():
 p=[[i/20,i/30,0] for i in range(21)];assert normalise_landmarks(p).shape==(63,)
def test_smoothing():
 s=PredictionSmoother(5,3,.6);assert [s.update("hello",.9) for _ in range(3)][-1]=="hello"
def test_learning():assert similarity([1,0],[1,0])==100 and "Excellent" in feedback(95)
def test_translation_fallback():assert "Telugu" in translate_text("hello","Telugu")
