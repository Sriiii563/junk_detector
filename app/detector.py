import easyocr
import re
from thefuzz import fuzz

class JunkDetector:
    def __init__(self, gpu=True):
        print("Initializing Cursive-Optimized Engine (English)...")
        self.reader = easyocr.Reader(['en'], gpu=gpu)
        from thefuzz import fuzz
        self.fuzz = fuzz
        self.junk_keywords = ["good morning", "blessed", "forwarded", "happy new year",
                              "gool night","gooh night", "mring", "mrng",
                               "gool morning","gooh morning", "gm", "gn" ]

    def analyze_image(self, cv2_img):
        # We use advanced parameters here
        results = self.reader.readtext(
            cv2_img, 
            detail=0, 
            paragraph=True,       # Crucial for cursive grouping
            contrast_ths=0.1,    # Try harder on low contrast
            adjust_contrast=0.7,  # Auto-adjust contrast
            rotation_info=[90, 180, 270] # Catch tilted 'Good Morning' stickers
        )
        
        full_text = " ".join(results).lower()
        print(f"   OCR raw: {full_text}") # See exactly what the AI sees
        
        for target in self.junk_keywords:
            score = self.fuzz.partial_ratio(target, full_text)
            if score > 70: # Lowered threshold slightly for 'dirty' cursive results
                return True, f"{target} ({score}%)"
        
        return False, None

    def _check_logic(self, text_list):
        import re
        full_text = " ".join(text_list).lower()
        clean_text = re.sub(r'[^a-z\s]', '', full_text) # Simple cleanup for English keywords
        
        for target in self.junk_keywords:
            # We check the raw full_text to allow for Hindi/Tamil characters
            score = self.fuzz.partial_ratio(target, full_text)
            if score > 80:
                return True, f"{target} ({score}%)"
        return False, None
    
    def is_junk(self, text_list):
        full_text = " ".join(text_list).lower()
        # Check similarity instead of exact match
        for target in self.junk_keywords:
            # partial_ratio looks for the target inside the longer string
            score = fuzz.partial_ratio(target, full_text)
            if score > 60: # 80% similarity threshold
                  return True, f"{target} (score: {score})"
        
        return False, None 