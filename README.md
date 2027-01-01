<p align="center">
  <img src="assets/header.svg" width="100%" alt="Anami James A, AI and ML engineer. A training curve and a validation curve draw themselves beside the name.">
</p>

<p align="center">
  <a href="https://anamijames.github.io/"><img src="assets/status.svg" width="100%" alt="Open to AI engineer, ML engineer and software engineer roles. Click to visit my portfolio."></a>
</p>

I build machine learning projects and try to understand every step well enough to explain it. I finished my B.E. in Computer Science and Engineering (IoT, Cyber Security and Blockchain) at Yenepoya Institute of Technology in 2026 as a VTU 8th rank holder. From February to May 2026 I was an AI intern at Inventeron Technologies, where I built a multi-model fraud-detection pipeline.

My projects usually end as something you can open and use, most often a Streamlit app. More of my work is on my portfolio: **[anamijames.github.io](https://anamijames.github.io/)**

## Selected work

| Project | What it does | Built with |
| --- | --- | --- |
| [**Fraud detection**](https://github.com/Anamijames/MultiModel-Fraud-Detection-System) (team project)<br>[Live demo](https://multimodel-fraud-detection-system.streamlit.app/) | Ranks 590K card transactions by fraud risk, where only 3.5% are fraud. Models train on the past and are tested on the future, with leakage-safe features. The best model, LightGBM, reaches ROC-AUC 0.913 and PR-AUC 0.562 on the test set. The app scores single payments or CSV batches and shows what drove a score. | Python, pandas, NumPy, scikit-learn, LightGBM, XGBoost, CatBoost, Optuna, Plotly, Streamlit |
| [**Offline Manga Studio**](https://github.com/Anamijames/Offline-Manga-Studio) | Translates Chinese, Japanese and Korean manga, manhua and manhwa pages into English entirely on your own machine. It finds the text and speech bubbles, translates each page in context with a local model, removes the original lettering and typesets the English back in. Runs on CPU, as a web app or from the command line. | Python, RapidOCR, ONNX Runtime, OpenCV, NumPy, Pillow, Qwen via Ollama, Streamlit, Docker |
| [**Seismic Reporter**](https://github.com/Anamijames/Seismic-Reporter-Enterprise-RAG)<br>[Live demo](https://seismic-reporter.streamlit.app/) | Answers questions about the last 30 days of earthquakes from the live USGS feed, with links to the source events. It combines meaning and keyword search, re-ranks the results, calculates counts and rankings directly instead of asking the LLM, and withholds answers the evidence does not support. | Python, FAISS, BM25, Sentence Transformers, cross-encoder re-ranking, Groq, Streamlit, pytest, Docker, GitHub Actions |


## Just pushed

<!-- RECENT:START -->
- [**Seismic-Reporter-Enterprise-RAG**](https://github.com/Anamijames/Seismic-Reporter-Enterprise-RAG): Hybrid RAG system for querying the last 30 days of global earthquakes from the live USGS feed, with FAISS + BM25 retrieval, cross-encoder re-ranking, guardrails, computed answers for count and ranking questions, an evaluation suite and a Streamlit UI. <sub>(Python, pushed 15 days ago)</sub>
- [**Offline-Manga-Studio**](https://github.com/Anamijames/Offline-Manga-Studio): Offline translator for Japanese, Chinese and Korean manga, manhwa and manhua into English. Uses RapidOCR, a local Qwen model via Ollama and OpenCV to translate and re-typeset speech bubbles, with a Streamlit web app and CLI. No cloud or API keys. <sub>(Python, pushed 15 days ago)</sub>
- [**MultiModel-Fraud-Detection-System**](https://github.com/Anamijames/MultiModel-Fraud-Detection-System): Time-aware fraud detection on 590K IEEE-CIS e-commerce transactions using LightGBM, XGBoost and CatBoost, with leakage-safe feature engineering, Optuna tuning and a Streamlit app for live and batch scoring. Test ROC-AUC 0.913, PR-AUC 0.562. <sub>(Jupyter Notebook, pushed 15 days ago)</sub>
- [**Automate-Your-Calendar-with-AI**](https://github.com/Anamijames/Automate-Your-Calendar-with-AI): In this project, I will demonstrate how to build an AI workflow in n8n that uses ChatGPT to turn a short message into a Google Calendar event. I'm doing this project to learn about AI workflow, using n8n and configure dynamic expressions and a system message for accurate scheduling. <sub>(pushed 29 days ago)</sub>
- [**URL-Shortener**](https://github.com/Anamijames/URL-Shortener): URL Shortener powered by a Python Flask API, a PostgreSQL database, and a Redis cache running together on the machine. <sub>(Python, pushed 29 days ago)</sub>
<!-- RECENT:END -->

## Toolbox

**Languages and data**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

**Machine learning**

![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-1A6AB1?style=flat-square)
![LightGBM](https://img.shields.io/badge/LightGBM-2E8B57?style=flat-square)
![CatBoost](https://img.shields.io/badge/CatBoost-B8860B?style=flat-square)
![Optuna](https://img.shields.io/badge/Optuna-3F5FA8?style=flat-square)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![Graph neural networks](https://img.shields.io/badge/Graph_neural_networks-0F766E?style=flat-square)

**LLMs and retrieval**

![RAG](https://img.shields.io/badge/RAG-5B4B8A?style=flat-square)
![Sentence Transformers](https://img.shields.io/badge/Sentence_Transformers-B45309?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=flat-square)
![Ragas](https://img.shields.io/badge/Ragas-7C3AED?style=flat-square)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white)
![Qwen](https://img.shields.io/badge/Qwen-615CED?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FC521F?style=flat-square)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![CrewAI](https://img.shields.io/badge/CrewAI-FF5A50?style=flat-square&logo=crewai&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)

**Vision and OCR**

![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-3B6E8F?style=flat-square)
![RapidOCR](https://img.shields.io/badge/RapidOCR-1F6FEB?style=flat-square)
![ONNX Runtime](https://img.shields.io/badge/ONNX_Runtime-005CED?style=flat-square&logo=onnx&logoColor=white)

**Apps, data stores and tooling**

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-FF4438?style=flat-square&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Django REST](https://img.shields.io/badge/Django_REST-092E20?style=flat-square&logo=django&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS-663399?style=flat-square&logo=css&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white)

**IoT and hardware**

![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00878F?style=flat-square&logo=arduino&logoColor=white)
![MAX30102](https://img.shields.io/badge/MAX30102-555555?style=flat-square)
![ThingSpeak](https://img.shields.io/badge/ThingSpeak-1F6FEB?style=flat-square)

## Commit trail

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Anamijames/Anamijames/output/github-snake-dark.svg">
  <img alt="My contribution graph with a snake eating the commits" src="https://raw.githubusercontent.com/Anamijames/Anamijames/output/github-snake.svg" width="100%">
</picture>

<sub>The list under "Just pushed" and the snake refresh themselves every day with <a href=".github/workflows/readme.yml">a GitHub Action</a>.</sub>
