import streamlit as st
import cv2
import numpy as np
from datetime import datetime
import time

st.set_page_config(page_title="Ghost Detector", layout="wide", page_icon="👻")

# Custom CSS
st.markdown("""
<style>
.big-font {font-size:30px !important; color: #00ff00; font-weight: bold;}
.alert-font {font-size:25px !important; color: #ff0000; font-weight: bold;}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-font">👻 GHOST DETECTOR AI</p>', unsafe_allow_html=True)

# Sidebar
st.sidebar.header("⚙️ Controls")
camera_index = st.sidebar.number_input("Camera Index", 0, 5, 0)
sensitivity = st.sidebar.slider("Sensitivity", 0.1, 1.0, 0.5)

motion_detect = st.sidebar.checkbox("Motion Detection", True)
thermal_detect = st.sidebar.checkbox("Thermal Detection", True)
orb_detect = st.sidebar.checkbox("Orb Detection", True)

run = st.sidebar.checkbox("🔴 RUN DETECTION")

# Main layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📹 Camera Feed")
    camera_frame = st.empty()
    
    st.subheader("🔥 Thermal View")
    thermal_frame = st.empty()

with col2:
    st.subheader("📊 Status")
    activity_metric = st.empty()
    stats_display = st.empty()
    alert_display = st.empty()

# Detection loop
if run:
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        st.error(f"❌ Cannot open camera {camera_index}")
        st.stop()
    
    st.sidebar.success("✅ Detection Running")
    
    motion_count = 0
    thermal_count = 0
    orb_count = 0
    prev_frame = None
    
    # Create placeholders
    FRAME_WINDOW = camera_frame.empty()
    THERMAL_WINDOW = thermal_frame.empty()
    
    while run:
        ret, frame = cap.read()
        if not ret:
            st.error("❌ Failed to read from camera")
            break
        
        # Process frame
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Enhance
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
        enhanced = clahe.apply(gray)
        
        detections = []
        score = 0
        
        # Motion Detection
        if motion_detect and prev_frame is not None:
            diff = cv2.absdiff(prev_frame, gray)
            _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
            motion_pixels = np.sum(thresh > 0)
            total_pixels = thresh.shape[0] * thresh.shape[1]
            motion_score = motion_pixels / total_pixels
            
            if motion_score > 0.02:
                motion_count += 1
                detections.append("MOTION")
                score += motion_score * 10
        
        # Thermal Anomaly
        if thermal_detect:
            mean_temp = np.mean(enhanced)
            std_temp = np.std(enhanced)
            hot_spots = enhanced > (mean_temp + 2 * std_temp)
            cold_spots = enhanced < (mean_temp - 2 * std_temp)
            thermal_score = max(np.sum(hot_spots), np.sum(cold_spots)) / (enhanced.shape[0] * enhanced.shape[1])
            
            if thermal_score > 0.05:
                thermal_count += 1
                detections.append("THERMAL")
                score += thermal_score * 20
        
        # Orb Detection
        if orb_detect:
            blurred = cv2.GaussianBlur(enhanced, (9, 9), 2)
            circles = cv2.HoughCircles(blurred, cv2.HOUGH_GRADIENT, dp=1, minDist=30,
                                      param1=50, param2=30, minRadius=5, maxRadius=50)
            
            if circles is not None:
                num_orbs = len(circles[0])
                orb_count += num_orbs
                detections.append(f"{num_orbs} ORBS")
                score += num_orbs * 5
                
                # Draw circles on frame
                for circle in circles[0]:
                    x, y, r = int(circle[0]), int(circle[1]), int(circle[2])
                    cv2.circle(frame, (x, y), r, (0, 255, 0), 3)
                    cv2.circle(frame, (x, y), 2, (0, 0, 255), 3)
        
        # Add timestamp and detections to frame
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, timestamp, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                   0.7, (0, 255, 0), 2)
        
        y_pos = 60
        for det in detections:
            cv2.putText(frame, f"DETECTED: {det}", (10, y_pos),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            y_pos += 30
        
        # Display camera feed (FIX: use_column_width instead of use_container_width)
        FRAME_WINDOW.image(frame, channels="BGR", use_column_width=True)
        
        # Display thermal view
        thermal_colored = cv2.applyColorMap(enhanced, cv2.COLORMAP_JET)
        THERMAL_WINDOW.image(thermal_colored, channels="BGR", use_column_width=True)
        
        # Update activity level
        activity_percent = min(100, int(score))
        
        if activity_percent < 30:
            status = "🟢 NORMAL"
            color = "green"
        elif activity_percent < 60:
            status = "🟡 ELEVATED"
            color = "orange"
        elif activity_percent < 80:
            status = "🟠 HIGH"
            color = "red"
        else:
            status = "🔴 EXTREME"
            color = "red"
        
        activity_metric.metric(
            label="Activity Level",
            value=f"{activity_percent}%",
            delta=status
        )
        
        # Update statistics
        stats_display.markdown(f"""
        **Detection Statistics:**
        - 🏃 Motion Events: {motion_count}
        - 🌡️ Thermal Anomalies: {thermal_count}
        - ⚪ Orbs Detected: {orb_count}
        """)
        
        # Show alert if high activity
        if score > sensitivity * 50:
            alert_display.markdown(
                f'<p class="alert-font">⚠️ PARANORMAL ACTIVITY!<br>{", ".join(detections)}</p>',
                unsafe_allow_html=True
            )
        else:
            alert_display.empty()
        
        prev_frame = gray.copy()
        
        # Small delay
        time.sleep(0.033)  # ~30 FPS
        
        # Check if still running
        if not st.session_state.get('run', True):
            break
    
    cap.release()
    st.sidebar.info("⏸️ Detection Stopped")

else:
    st.info("👆 Click 'RUN DETECTION' in sidebar to start")
