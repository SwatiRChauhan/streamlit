import streamlit as st
import cv2
from detector import detect_objects
from vision import detect_walls, detect_path
from logic import decide_alert
from voice import speak

st.set_page_config(page_title="Vision Companion", layout="centered")

if "run" not in st.session_state:
    st.session_state.run = False

def toggle():
    st.session_state.run = not st.session_state.run

# UI
st.title("👁️ Vision Companion")
st.caption("Audio-first blind navigation assistant")

if st.button("Start / Stop"):
    toggle()

frame_window = st.empty()

if st.session_state.run:
    cap = cv2.VideoCapture(0)

    while st.session_state.run:
        ret, frame = cap.read()
        if not ret:
            break

        h, w, _ = frame.shape

        detections = detect_objects(frame)
        wall = detect_walls(frame)
        path = detect_path(frame)

        alert = decide_alert(detections, wall, path, w)

        speak(alert)

        # Draw detections
        for obj in detections:
            x1, y1, x2, y2 = obj["box"]
            label = obj["label"]

            cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)
            cv2.putText(frame, label, (x1,y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

        frame_window.image(frame, channels="BGR")

    cap.release()