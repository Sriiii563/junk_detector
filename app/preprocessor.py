import cv2
import numpy as np

def dilate_image(img):
    # This 'thickens' the black parts of the image
    # For cursive, this helps connect thin strokes
    kernel = np.ones((2,2), np.uint8)
    # We use erode if text is black on white, dilate if white on black
    # Assuming standard dark text on light background:
    dilated = cv2.erode(img, kernel, iterations=1) 
    return dilated

def adaptive_threshold(img):
    # Better than Otsu for uneven lighting (common in mobile photos)
    return cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                 cv2.THRESH_BINARY, 11, 2)

def sharpen_image(img):
    # Create a sharpening kernel
    kernel = np.array([[-1,-1,-1], 
                       [-1, 9,-1],
                       [-1,-1,-1]])
    # Apply the kernel to the image
    sharpened = cv2.filter2D(img, -1, kernel)
    return sharpened


def scale_image(image_path, target_width=1000):
    img = cv2.imread(image_path)
    if img is None:
        return None
    
    # Simple logic: If it's too big, shrink it to save GPU memory
    height, width = img.shape[:2]
    if width > target_width:
        ratio = target_width / float(width)
        new_dim = (target_width, int(height * ratio))
        img = cv2.resize(img, new_dim, interpolation=cv2.INTER_AREA)
    
    return img 

def apply_ocr_cleaning(img):
    # 1. Convert to grayscale if not already
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img
        
    # 2. Adaptive Thresholding (Makes text black, background white)
    clean_img = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    
    # 3. Denoising (Optional: removes small speckles)
    clean_img = cv2.medianBlur(clean_img, 3)
    
    return clean_img