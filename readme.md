# ✈️ Tweet Sentiment Analyzer using Gemini API

## 📌 Overview

A simple LLM-powered application built with **Python, Google Gemini API, and Streamlit**. It analyzes airline-related tweets and classifies their sentiment as positive, neutral, or negative using customizable system instructions.

## ✨ Features

- 💬 Analyze airline tweet sentiment.
- 📝 Choose predefined system instruction templates.
- ⚙️ Create or customize your own system instructions.
- 📊 Track token usage and response latency.
- 🛡️ Handle API errors.

## 🛠️ Technologies Used

- 🐍 Python
- 🤖 Google Gemini API
- 🌐 Streamlit
- 🔑 Python-dotenv

## 📂 Project Structure

```text
Tweet-Sentiment-Analyzer/
│
├── 📄 app.py
├── 📄 llm_utils.py
├── 📄 requirements.txt
├── 🔐 .env
└── 📘 README.md
```

## 🚀 Installation and Setup

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd Tweet-Sentiment-Analyzer
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure API Key

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

🔗 Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 4️⃣ Run the Application

```bash
streamlit run app.py
```

## 📝 Usage

1. 📋 Select a system instruction template.
2. ✏️ Customize the instructions if needed.
3. 💬 Enter an airline-related tweet.
4. ▶️ Click **Run Gemini** to generate the sentiment analysis.

## 👨‍💻 Author

**Sarju Patel**

🔗 [GitHub Profile](https://github.com/PatelSarju)
