# 🛡️ NeuroGuard: AI-Based Network Intrusion Detection

![Banner](https://capsule-render.vercel.app/api?type=waving&color=0d1117&height=300&section=header&text=NeuroGuard%20IDS&fontSize=90&animation=fadeIn&fontAlignY=38&desc=Next-Gen%20Behavioral%20Cybersecurity%20Powered%20by%20GenAI&descAlignY=55&descAlign=50)

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google%20bard&logoColor=white)](https://ai.google.dev/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](./LICENSE)

**An intelligent Intrusion Detection System (IDS) that moves beyond signatures. NeuroGuard uses Unsupervised Learning to detect anomalies and Generative AI to explain them.**

[View Demo](#-screenshots) • [Report Bug](https://github.com/YourUsername/NeuroGuard/issues) • [Request Feature](https://github.com/YourUsername/NeuroGuard/issues)

</div>

---

## 📖 Overview

Traditional firewalls rely on "signatures"—they only know what they've seen before. **NeuroGuard** is different. It uses **Isolation Forest** algorithms to learn the "behavior" of your network. When it sees something unusual (a zero-day anomaly), it flags it.

But we didn't stop there. Instead of just giving you a cryptic error code, NeuroGuard integrates **Google Gemini 2.0 Agents** to analyze the packet payload and explain the threat in plain English, acting as an automated Security Operations Center (SOC) analyst.

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **👀 Live Packet Sniffer** | Real-time capture of TCP, UDP, and ICMP traffic using `Scapy`. |
| **🧠 Anomaly Detection** | Uses **Unsupervised Machine Learning** (Isolation Forest) to detect zero-day threats without prior training data. |
| **🤖 AI Forensics Agent** | A **Generative AI Agent** (Gemini 2.0 Flash) analyzes suspicious packets and generates a human-readable threat report. |
| **📊 Interactive Dashboard** | A stunning web UI built with **Streamlit** to visualize traffic patterns and alerts. |
| **📁 Auto-Logging** | Automatically captures and saves traffic data to CSV for historical analysis. |

---

## 🏗️ Architecture

How NeuroGuard processes a threat in milliseconds:

```mermaid
graph LR
    A[Attacker] -->|Malicious Packet| B(Sniffer.py)
    B -->|Raw Data| C{Detector.py}
    C -->|Normal Traffic| D[Log & Ignore]
    C -->|Anomaly Detected!| E[AI Agent]
    E -->|Context + Payload| F[Google Gemini API]
    F -->|Threat Report| G[Streamlit Dashboard]
    G -->|Alert| H[Security Analyst]
