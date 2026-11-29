"""Stable live predictions from a moving window."""
from collections import Counter,deque
class PredictionSmoother:
    def __init__(self,size=7,min_votes=5,min_confidence=.65):self.items=deque(maxlen=size);self.min_votes=min_votes;self.min_confidence=min_confidence
    def update(self,label,confidence):
        self.items.append((label,float(confidence)))
        valid=[x for x in self.items if x[1]>=self.min_confidence]
        if not valid:return None
        label,count=Counter(x[0] for x in valid).most_common(1)[0]
        return label if count>=self.min_votes else None
