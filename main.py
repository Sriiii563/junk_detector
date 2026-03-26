import os
import shutil
from app.preprocessor import scale_image
from app.detector import JunkDetector

def main():
    # Initialize our objects
    detector = JunkDetector(gpu=True)
    
    source = "test_images"
    destination = "trash_candidates"
    os.makedirs(destination, exist_ok=True)

    for filename in os.listdir(source):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            path = os.path.join(source, filename)
            
            # 1. Preprocess
            img = scale_image(path)
            
            # 2. Detect
            is_junk, reason = detector.analyze_image(img)
            
            # 3. Action
            if is_junk:
                print(f"[!] {filename} flagged as JUNK (Keyword: {reason})")
                shutil.move(path, os.path.join(destination, filename))
            else:
                print(f"[-] {filename} appears CLEAN")

if __name__ == "__main__":
    main()