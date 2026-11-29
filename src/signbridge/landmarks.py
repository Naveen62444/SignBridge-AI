"""Landmark feature utilities shared by live inference and training."""
from __future__ import annotations
import numpy as np

def normalise_landmarks(points:list[list[float]])->np.ndarray:
    arr=np.asarray(points,dtype=np.float32)
    if arr.shape!=(21,3):raise ValueError("Expected 21 hand landmarks with x, y and z")
    arr=arr-arr[0]
    scale=float(np.max(np.linalg.norm(arr[:,:2],axis=1)))
    if scale<=1e-8:raise ValueError("Landmarks have no usable scale")
    return (arr/scale).reshape(-1)

def handed_feature(label:str)->float:return 1.0 if label.lower()=="right" else -1.0
