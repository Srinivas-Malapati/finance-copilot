# 💰 Finance Copilot (LLM-Powered)

Finance Copilot is an AI-powered assistant that helps you analyze expenses, income, and financial patterns.  
Built using **Streamlit**, **LangChain**, **ChromaDB**, and **LLMs**, it enables natural language queries and generates insights in real time.  

---

## 🚀 Features
- Ask natural **financial questions** in plain English.  
- Generate **AI-powered financial summaries**.  
- Visualize **income vs expenses** with charts.  
- Secure handling of `.env` files (API keys not committed).  

---

## 🛠️ Tech Stack
- [Streamlit](https://streamlit.io/) – interactive UI  
- [LangChain](https://python.langchain.com/) – LLM orchestration  
- [Chroma](https://www.trychroma.com/) – vector database  
- [OpenAI / Ollama](https://ollama.com/) – LLM integration  

---

## 📸 Screenshot

<p align="center">
  <img src="assets/screenshot.png" alt="Finance Copilot Screenshot" width="800">
</p>

---

## ⚡ Setup & Run

1. Clone the repo:
   ```bash
   git clone https://github.com/Srinivas-Malapati/finance-copilot.git
   cd finance-copilot
   ```

2. Create & activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add your API key in `.env`:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

---

## 📂 Project Structure
```
Finance Copilot/
│── app.py               # Main Streamlit app
│── finance_utils.py     # Helper functions
│── requirements.txt     # Dependencies
│── .env.example         # Example env file
│── assets/
│    └── screenshot.png  # App Screenshot
└── README.md
```

---

## 📝 License
This project is licensed under the MIT License.  
See the [LICENSE](LICENSE) file for details.
