import easyocr
import cv2
import os
import shutil
import torch

# 1. Initialize the Reader ONE time
# 'en' = English. gpu=True uses your NVIDIA card (CUDA).
print("Loading OCR Model... (This might take a moment)")
reader = easyocr.Reader(['en'], gpu=True) 
print("Model Loaded!")

# Check if PyTorch can detect and use the GPU
print(f"CUDA Available: {torch.cuda.is_available()}")

# Print the specific CUDA version PyTorch is using
print(f"PyTorch linked CUDA Version: {torch.version.cuda}")