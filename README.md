# 💸 Finance Copilot (Local LLaMA via Ollama)

A Streamlit app that visualizes a user’s finances from a CSV and answers budgeting questions using a **local LLM** (Ollama + LLaMA/Mistral).  
- UI: **Streamlit**
- Charts: **Plotly**
- LLM: **Ollama** (`llama3` by default)
- Data: simple CSV (one row per user)

---

## 📸 Screenshot

<p align="center">
  <img src="finance_copilot_full_clean.png" alt="Finance Copilot UI" width="800">
</p>

---

## 📂 Project Structure

```
.
├── app.py                 # Streamlit UI + charts + LLM chat
├── finance_utils.py       # format_user_profile() helper
├── requirements.txt       # Python deps (optional)
├── sample_finances.csv    # Example CSV (optional)
├── finance_copilot_full_clean.png  # Screenshot for README
└── README.md
```

---

## 🧰 Requirements

- Python 3.9+
- [Ollama](https://ollama.com/) installed and running locally
- (Optional) A virtual environment

### Python packages
```
streamlit
pandas
plotly
ollama
python-dotenv
```

---

## ⚙️ Setup

```bash
# 1) Install Ollama & pull model
ollama serve
ollama pull llama3

# 2) Create & activate venv
python -m venv .venv
source .venv/bin/activate

# 3) Install deps
pip install -r requirements.txt
```

---

## 🧾 CSV Format

| Name | Income | Rent | Groceries | Insurance | Utilities | Transport | Disposable_Income | Desired_Savings |
|------|--------|------|-----------|-----------|-----------|-----------|-------------------|-----------------|
| Alice | 90000 | 2500 | 600 | 200 | 180 | 220 | 3000 | 12000 |

---

## 🚀 Run

```bash
streamlit run app.py
```

---

## 🧠 How it works

- `format_user_profile()` → builds natural language profile  
- `app.py` → UI, charts, LLM  
- Model call → `ollama.chat(model="llama3", ...)`

---

## 🧪 Sample Data

```csv
Name,Income,Rent,Groceries,Insurance,Utilities,Transport,Disposable_Income,Desired_Savings
Alice,90000,2500,600,200,180,220,3000,12000
Bob,72000,1800,500,180,150,200,2200,8000
```

---

## 🛠 Troubleshooting

- FileNotFound → upload CSV in UI  
- Ollama error → ensure `ollama serve` running + model pulled  
- Charts error → ensure numeric columns

---

## 📄 License

MIT (or your choice)
