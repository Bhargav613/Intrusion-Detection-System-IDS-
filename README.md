# Intrusion Detection System (IDS)

##  Project Overview
This project implements a **Network Intrusion Detection System (IDS)** capable of monitoring live traffic, extracting features, and detecting malicious activities in real time.  
The IDS uses **Python, Scapy, and Machine Learning models** to classify traffic into normal and attack categories such as **DoS, Port Scans (Nmap), and Ping**.


Goals
- Detect and classify suspicious network traffic patterns.
- Provide real-time monitoring using **packet sniffing and feature extraction**.
- Enhance security by identifying attacks like **hping DoS, Nmap scans, and normal ICMP traffic**.
- Generate detailed logs and reports for analysis.

## Features
- **Packet Capture**: Uses Scapy to sniff and parse network packets.  
- **Feature Extraction**: Converts raw packets into structured ML features.  
- **Machine Learning Detection**: Classifies packets as Normal, DoS, or Scan using trained models.  
- **Real-time Alerts**: Displays suspicious activity instantly in the console/log file.  
- **Extensible**: Can be expanded to detect more attack types.  

## Tech Stack
- **Programming Language**: Python  
- **Libraries**: Scapy, Pandas, Scikit-learn, Joblib, Numpy  
- **Environment**: VirtualBox & VMware (Kali Linux as Attacker/Sensor, Metasploitable2 as Target)  

Project Structure
IDS-Project/
│── trainer.py # Train ML model with dataset
│── detector.py # Real-time packet capture & detection
│── packet_features.py # Packet to features extractor
│── models/ # Saved ML models
│── datasets/ # Training datasets
│── reports/ # Generated reports/logs
│── README.md # Documentation
Usage

cd IDS-Project
2️Train Model
python trainer.py
3️Run IDS
sudo python detector.py
Example Output
csharp
Copy code
[ALERT] DoS Attack Detected from 192.168.1.10
[INFO] Normal Traffic: ICMP Echo Request
[ALERT] Port Scan Detected from 192.168.1.15
Future Enhancements
Add detection for SQL Injection & XSS in HTTP traffic.

Develop a web-based dashboard for visualization.

Improve accuracy with Deep Learning models.

Enable distributed IDS deployment across multiple nodes.
