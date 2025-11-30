# 🤖 Q&A Chatbot using Ollama + LangChain + Streamlit

A lightweight **AI Question-Answer Chatbot**, powered by **Ollama model**, built with **LangChain**, and served via **Streamlit**.  

> ⚠️ **Note:** This app runs **locally only**. Deployment on Streamlit Cloud is not supported because Ollama models are not available as a public API.

---

## 🖱 How to Use

1. **Install Ollama**  
   - Make sure you have Ollama installed and the desired model downloaded locally.  
   - For more info: [Ollama Docs](https://ollama.com/docs)

2. **Select a Model**  
   - Choose from your installed Ollama models in the sidebar (e.g., `gemma3:1b`).  
   - Only models installed locally will work.

3. **Adjust Response Settings**  
   - **Temperature:** Controls creativity of responses (0.0 = precise, 1.0 = creative).  
   - **Max Tokens:** Maximum length of the generated response.

4. **Ask a Question**  
   - Type your question in the main input box.  
   - The chatbot will provide a helpful answer based on the selected Ollama model.

---

## 🚀 Features

- ⚡ Fast local inference with Ollama LLMs  
- 🎯 Ask any question and get professional answers  
- 🎛 Adjustable temperature and max token sliders  
- 🧩 Clean LangChain pipeline for modular prompts  

---

## 🛠 Tech Stack

| Technology       | Purpose                                  |
|-----------------|------------------------------------------|
| **Ollama**       | Local LLM inference                      |
| **LangChain**    | Prompt templates & chains                 |
| **Streamlit**    | Front-end web UI                          |
| **Python 3.10+**| Programming language                      |

---

## 📁 Project Structure

```bash
Ollama-QnA-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```
---
## ⚙️ Installation & Setup
-1️⃣ Clone the repository
```bash
git clone https://github.com/sush-sp777/Ollama-QnA-Chatbot.git
cd Ollama-QnA-Chatbot
```
- 2️⃣ Create a virtual environment
```bash
python -m venv venv
```
- 3️⃣ Activate the virtual environment
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```
- 4️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
---
🔐 Environment Variables (.env)

Create a .env file in the project root
```bash
LANGCHAIN_API_KEY=your_langchain_api_key
```
---
- ▶️ Running the App
```bash
streamlit run app.py
```
