"""Duolingo-style practice scoring from reference and learner landmark vectors."""
import numpy as np
def similarity(reference,attempt):
    a=np.asarray(reference,float);b=np.asarray(attempt,float)
    if a.shape!=b.shape:raise ValueError("Reference and attempt must have matching shapes")
    denom=np.linalg.norm(a)*np.linalg.norm(b)
    if denom==0:raise ValueError("Vectors must be non-zero")
    score=float(np.dot(a,b)/denom);return max(0.0,min(100.0,(score+1)*50))
def feedback(score):
    if score>=90:return "Excellent match. Hold the shape steadily and repeat once more."
    if score>=75:return "Good attempt. Review hand orientation and finger position."
    if score>=55:return "Getting closer. Slow down and compare the handshape carefully."
    return "Try again. Reposition the hand inside the guide and copy each finger position."
