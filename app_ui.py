import streamlit as st
import os
from PIL import Image
from app.detector import JunkDetector
from app.preprocessor import scale_image
import shutil

# 1. Page Config
st.set_page_config(page_title="Junk Photo Cleaner", layout="wide")
st.title("📸 AI Smart Gallery Cleaner")

# 2. Initialize Detector (Cached so it doesn't reload every time you click a button)
@st.cache_resource
def load_detector():
    return JunkDetector(gpu=True)

detector = load_detector()

# 3. Sidebar Configuration
source_path = st.sidebar.text_input("Source Folder", value="test_images")
trash_path = "trash_candidates"

if st.sidebar.button("Scan Folder"):
    st.session_state['files_to_review'] = []
    
    files = [f for f in os.listdir(source_path) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
    
    progress_bar = st.progress(0)
    for idx, filename in enumerate(files):
        path = os.path.join(source_path, filename)
        
        # Run Detection
        img_cv = scale_image(path)
        is_junk, reason = detector.analyze_image(img_cv)
        
        if is_junk:
            st.session_state['files_to_review'].append({
                "name": filename,
                "path": path,
                "reason": reason
            })
        
        progress_bar.progress((idx + 1) / len(files))

# 4. The Review Gallery
if 'files_to_review' in st.session_state and st.session_state['files_to_review']:
    st.subheader(f"Found {len(st.session_state['files_to_review'])} potential junk images")
    
    # Create a grid
    cols = st.columns(3)
    to_move = []

    for idx, item in enumerate(st.session_state['files_to_review']):
        with cols[idx % 3]:
            st.image(item['path'], caption=f"Reason: {item['reason']}", use_container_width=True)
            # Checkbox: Default is TRUE (Move it)
            should_move = st.checkbox(f"Move {item['name']}", value=True, key=item['path'])
            if should_move:
                to_move.append(item)

    if st.button("🚀 Move Selected to Trash Folder"):
        os.makedirs(trash_path, exist_ok=True)
        for item in to_move:
            shutil.move(item['path'], os.path.join(trash_path, item['name']))
        st.success(f"Moved {len(to_move)} files!")
        st.balloons()