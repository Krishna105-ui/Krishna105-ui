<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Krishna Anand Patel: AI/ML Engineer, Computer Vision, Deep Learning" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/krishnapatel105/"><img alt="LinkedIn: krishnapatel105" src="https://img.shields.io/badge/LinkedIn-krishnapatel105-0A66C2?style=flat-square"></a>
  <a href="https://leetcode.com/u/KrishnaKurmi_141/"><img alt="LeetCode problems solved" src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FKrishna105-ui%2FKrishna105-ui%2Fmain%2Fassets%2Fleetcode.json&style=flat-square&cacheSeconds=3600"></a>
</p>

## About

I build AI systems that perceive the physical world, and I take them all the way to working software:
the model, the logic that decides what to trust, the tests, and a desktop app someone can install.

- **Computer vision:** detection, segmentation, tracking and human-activity recognition
- **3D perception:** structure-from-motion, monocular depth and Gaussian splatting
- **Trustworthy ML:** Grad-CAM explanations, deterministic safety logic and reproducible evaluation
- **Local-first AI:** speech and LLM apps that run on the device and keep data private

Every repository below has automated tests in GitHub Actions, documented setup and a one-click Windows launcher.

## Featured projects

<table>
<tr>
<td width="50%" valign="top">

### [Semantic 3D Studio](https://github.com/Krishna105-ui/semantic-3d-studio)
Turns ordinary videos into textured, semantically labelled 3D maps and Gaussian splats, in a native desktop app.

`Rust` `Tauri 2` `COLMAP` `Depth Anything` `Mask2Former` `Three.js`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/semantic-3d-studio/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/semantic-3d-studio/actions)

</td>
<td width="50%" valign="top">

### [AEGIS: AI activity recognition for space experiments](https://github.com/Krishna105-ui/AI-HAR-For-BAS)
Offline edge assistant that recognises hand–object actions, checks every experiment step against a deterministic protocol state machine and gives voice guidance. Smart India Hackathon 2026 (SIH26174).

`OpenCV` `MediaPipe` `YOLO / ONNX` `FastAPI` `React`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/AI-HAR-For-BAS/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/AI-HAR-For-BAS/actions)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Waste Sorting Quality Controller](https://github.com/Krishna105-ui/waste-sorting-controller)
Classifies, detects and segments waste on a recycling conveyor, tracks objects, estimates stream purity and explains each decision with Grad-CAM.

`PyTorch` `NumPy from scratch` `Grad-CAM` `VAE` `Tauri`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/waste-sorting-controller/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/waste-sorting-controller/actions)

</td>
<td width="50%" valign="top">

### [Meeting Summarizer](https://github.com/Krishna105-ui/meeting-summarizer)
Private meeting recorder and summariser for Hindi, English and Hinglish. Speech recognition and the language model both run on the device.

`faster-whisper` `Ollama` `Transformers` `FastAPI`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/meeting-summarizer/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/meeting-summarizer/actions)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Location Predictor](https://github.com/Krishna105-ui/location-predictor)
Learns movement routines from GPS history and predicts the next place, with maps and an offline assistant.

`Markov chains` `XGBoost` `Random Forest` `Folium` `Streamlit`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/location-predictor/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/location-predictor/actions)

</td>
<td width="50%" valign="top">

### [News Intel](https://github.com/Krishna105-ui/news-intel)
Analyses news coverage of any topic: tone, themes, momentum and regional spread.

`Google News RSS` `VADER` `TF-IDF + K-means` `Streamlit`

[![CI](https://img.shields.io/github/actions/workflow/status/Krishna105-ui/news-intel/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Krishna105-ui/news-intel/actions)

</td>
</tr>
</table>

## Tech stack

| | |
|---|---|
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Rust](https://img.shields.io/badge/Rust-CE422B?style=flat-square&logo=rust&logoColor=white) |
| **Deep learning & ML** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![XGBoost](https://img.shields.io/badge/XGBoost-189FDD?style=flat-square) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) |
| **Vision & 3D** | ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) ![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=flat-square&logo=mediapipe&logoColor=white) ![Ultralytics YOLO](https://img.shields.io/badge/Ultralytics%20YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white) ![ONNX Runtime](https://img.shields.io/badge/ONNX%20Runtime-005CED?style=flat-square&logo=onnx&logoColor=white) ![COLMAP](https://img.shields.io/badge/COLMAP-4B5563?style=flat-square) ![Open3D](https://img.shields.io/badge/Open3D-2E7D32?style=flat-square) ![Three.js](https://img.shields.io/badge/Three.js-333333?style=flat-square&logo=threedotjs&logoColor=white) |
| **Speech & LLMs** | ![Whisper](https://img.shields.io/badge/faster--whisper-412991?style=flat-square) ![Ollama](https://img.shields.io/badge/Ollama-333333?style=flat-square&logo=ollama&logoColor=white) |
| **Apps & services** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) ![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![Tauri](https://img.shields.io/badge/Tauri-24C8DB?style=flat-square&logo=tauri&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) |
| **Engineering** | ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) |
