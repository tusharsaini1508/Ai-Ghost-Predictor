# 👻 Ghost Detector AI

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-red.svg)](https://streamlit.io/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.0%2B-green.svg)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Ever felt a chill in the room? Thought you saw something from the corner of your eye? Now you can *scientifically* (not really) investigate!

This Streamlit application uses your webcam and OpenCV to "detect" paranormal phenomena in real-time. It's a fun computer vision project that simulates ghost-hunting tools by looking for motion, thermal "anomalies," and "orbs."

---

## 📺 See The Demo

Watch this project in action in the official SKILLNET demo video!

[![AI Ghost Detector Demo](https://img.youtube.com/vi/Oa73X-QZXok/0.jpg)](https://youtu.be/Oa73X-QZXok)

*(Click the image to watch the YouTube video)*

---

## ✨ Features

* **📹 Live Camera Feed:** See what the camera sees, with a timestamp and any active detections overlaid.
* **🔥 Simulated Thermal View:** Applies a CLAHE filter and JET colormap to your webcam feed to simulate a thermal camera.
* **🏃 Motion Detection:** Detects sudden changes in the video feed using frame differencing. Was it the wind... or something else?
* **🌡️ Thermal Anomaly Detection:** Finds unusual "hot" and "cold" spots (based on pixel intensity outliers) that don't belong.
* **⚪ Orb Detection:** Uses OpenCV's Hough Circle Transform to find "orbs" floating in the frame. (Note: Often just dust particles, but who knows?)
* **📊 Real-time Dashboard:**
    * Monitors the "Paranormal Activity Level" on a live-updating metric.
    * Logs all detection events (Motion, Thermal, Orbs) in real-time.
    * Displays a "⚠️ PARANORMAL ACTIVITY!" alert when the activity score exceeds the sensitivity threshold.
* **⚙️ Adjustable Controls:** Use the sidebar to fine-tune the `Camera Index`, `Sensitivity`, and toggle specific detectors on or off.

---

## 🛠️ Tech Stack

* **Framework:** **Streamlit** (for the web app UI)
* **Computer Vision:** **OpenCV** (`opencv-python`)
* **Numerical Processing:** **NumPy**

---

## 🚀 How to Run

### 1. Prerequisites

* Python 3.7+
* A webcam

### 2. Installation

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/your-username/ghost-detector-ai.git](https://github.com/your-username/ghost-detector-ai.git)
    cd ghost-detector-ai
    ```

2.  **Create a virtual environment (recommended):**
    ```sh
    python -m venv venv
    ```
    * On Windows: `venv\Scripts\activate`
    * On macOS/Linux: `source venv/bin/activate`

3.  **Install the dependencies:**
    Create a `requirements.txt` file in the project folder:

    ```txt
    streamlit
    opencv-python-headless
    numpy
    ```

    Then run:
    ```sh
    pip install -r requirements.txt
    ```

### 3. Launch the App

1.  Run the Streamlit app from your terminal (make sure your virtual environment is active):
    ```sh
    streamlit run main.py
    ```
    *(Assuming your Python file is named `main.py`)*

2.  Streamlit will automatically open a new tab in your browser.

3.  Click "🔴 **RUN DETECTION**" in the sidebar to start your investigation!

---

## 🎮 How It "Works" (The "Science")

This app is a fun demonstration of basic computer vision techniques, not a real paranormal detector. Here's what's happening under the hood:

* **Motion:** `cv2.absdiff()` finds the pixel-by-pixel difference between the current frame and the previous one. A large difference means "motion."
* **Thermal View:** This is a simulated view. It converts the image to grayscale, applies **CLAHE** (`cv2.createCLAHE`) to enhance local contrast, and then uses `cv2.applyColorMap()` with `COLORMAP_JET` to make it look like a thermal camera.
* **Thermal Anomalies:** It calculates the mean and standard deviation of the "thermal" (enhanced grayscale) image. Any pixels that are 2+ standard deviations above (hot) or below (cold) the mean are flagged as "anomalies."
* **Orbs:** It applies a Gaussian blur (`cv2.GaussianBlur`) to reduce noise and then uses `cv2.HoughCircles()` to find circular shapes. This function is great at finding circles, whether they are dust motes, lens flares, or... *orbs*.

---

## ⚠️ Disclaimer

**This application is for entertainment purposes only.** As shown in the demo video, it detects "anomalies" based on simple CV principles (e.g., a person covering themselves with a cloth [02:15]). It does not actually detect ghosts, spirits, or any real paranormal activity.

Have fun with it, but please don't call the Ghostbusters based on its results!

---

## 📄 License

This project is licensed under the MIT License.

Copyright (c) 2025 Tushar Saini

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
