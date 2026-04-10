# Disaster Management AI Agent

## Project Overview

The **Disaster Management AI Agent** is an intelligent system that helps users quickly get information about natural disasters such as floods, earthquakes, cyclones, landslides, and heatwaves.

This project demonstrates an **Agentic AI system** built using **Groq LLM** and **LangChain**, where the AI agent can decide whether to:

* Use a disaster information tool
* Generate a response using an LLM

The system also includes a **Streamlit web interface** for interactive usage.

---

## Objective

To design and implement an AI-powered assistant that:

* Accepts user queries related to disasters
* Detects disaster-related keywords
* Provides quick disaster alerts
* Uses LLM for general queries
* Demonstrates real-world Agentic AI workflow

---

## Technologies Used

* Python
* Groq LLM (llama-3.1-8b-instant)
* LangChain
* Streamlit
* dotenv (for API key security)

---

## Features

* AI-based disaster query handling
* Tool-based response for disaster alerts
* LLM-based response for general questions
* Simple Streamlit user interface
* Secure API key handling using .env
* Easy to extend with real-time APIs

---

## Project Structure

```
Disaster-Management-AI-Agent
│
├── app.py                # CLI-based AI agent
├── streamlit_app.py      # Streamlit web interface
├── final ai report.pdf   # Project report
├── requirements.txt      # Required libraries
├── .gitignore            # Ignored files
└── README.md             # Project documentation
```

---

## How to Run the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

### Add API Key

Create `.env` file and add:

```
GROQ_API_KEY=your_api_key_here
```

### Run Streamlit app

```bash
streamlit run streamlit_app.py
```

### Run CLI version

```bash
python app.py
```

---

## Future Improvements

* Real-time disaster API integration
* Location-based alerts
* Map visualization
* SMS/email alerts
* Cloud deployment

---

## Learning Outcomes

* Understanding Agentic AI systems
* Using LangChain with Groq LLM
* Building AI-powered applications
* Creating Streamlit interfaces
* Secure handling of API keys

---

## Author

K.Reddy Saketh - 2023003359
K.Pragna Sree - 2023003437
