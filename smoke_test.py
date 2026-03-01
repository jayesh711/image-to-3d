import torch
from depth_anything_3.api import DepthAnything3

if torch.cuda.is_available():
    print("GPU is ready")
else:   
    print("GPU NOT FOUND")
