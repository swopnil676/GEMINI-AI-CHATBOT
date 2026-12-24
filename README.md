# 🤖 Gemini AI Chatbot

An intelligent AI-powered chatbot built using **Python, Streamlit, and Google Gemini 3.8 Flash API**. It provides interactive conversations, contextual chat history, and a modern dark-themed user interface.

---

## 📸 Application Preview

<img width="1910" height="805" alt="image" src="https://github.com/user-attachments/assets/49be9eb2-cc73-43b6-9b08-4c6af741c339" />

\<div align="center">
&#x20; \<img src="assets/application-preview\.png" alt="Gemini AI Chatbot Application Preview" width="100%">
&#x20; \<p>\<i>Gemini AI Chatbot – Modern Streamlit Interface\</i>\</p>
\</div>

---

## 🚀 Live Application

🌐 **Live Demo:** [Gemini AI Chatbot](https://gemini-ai-chatbot-fbdyj3wveuddsuxzxphpch.streamlit.app/)

## ✨ Features

- 🤖 **Google Gemini 3.8 Flash:** Powered by Google's Gemini AI model.
- 💬 **Interactive Chat:** Ask questions and receive AI-generated responses in real time.
- 🧠 **Contextual Conversations:** Maintains conversation context using chat history.
- 🎨 **Modern UI:** Responsive, dark-themed interface with purple and cyan accents.
- 📂 **Chat Management:** Start new conversations or clear existing chat history.
- ⚡ **Fast Responses:** Efficient AI-powered response generation.
- 🔐 **Secure API Integration:** Uses environment variables and Streamlit Secrets to protect API credentials.
- ☁️ **Cloud Deployment:** Hosted on Streamlit Community Cloud.

## 🛠️ Tech Stack

| Technology              | Purpose                         |
| ----------------------- | ------------------------------- |
| Python                  | Core programming language       |
| Streamlit               | Interactive web application     |
| Google Gemini 3.8 Flash | Generative AI model             |
| Google GenAI SDK        | Gemini API integration          |
| Python-dotenv           | Environment variable management |

## 📁 Project Structure

```text
GEMINI-AI-CHATBOT/
│
├── app.py                  # Streamlit application
├── Main-Logic.py           # Main chatbot logic
├── requirements.txt        # Project dependencies
├── .env                    # API credentials (local only)
├── .gitignore              # Git ignored files
├── README.md               # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/swopnil676/GEMINI-AI-CHATBOT.git
```

### 2. Navigate to the project directory

```bash
cd GEMINI-AI-CHATBOT
```

### 3. Create a virtual environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_google_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 6. Run the application

```bash
streamlit run app.py
```

Open your browser at:

```text
http://localhost:8501
```

## 🔑 Environment Variables

| Variable         | Description                          |
| ---------------- | ------------------------------------ |
| `GEMINI_API_KEY` | Google Gemini API authentication key |

**Security Note:** Never upload your `.env` file or expose your API key in public repositories. For Streamlit Cloud deployment, configure your key through the application's Secrets settings.

## ☁️ Deployment

This project is deployed using **Streamlit Community Cloud**.

To deploy your own version:

1. Fork or upload the repository to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository.
4. Select `app.py` as the main application file.
5. Add your `GEMINI_API_KEY` under App Settings → Secrets.
6. Deploy your application.

## 🔮 Future Improvements

- 🎙️ Voice input and speech interaction.
- 📎 File and document uploads.
- 💾 Persistent conversation storage.
- ⚡ Streaming AI responses.
- 📝 Chat export and download functionality.

## 👨‍💻 Developer

**Swopnil Biswas**

Aspiring Software Engineer | Python Developer | AI/ML Enthusiast

- GitHub: [@swopnil676](https://github.com/swopnil676)
- LinkedIn: [Swopnil Biswas](https://linkedin.com/in/swopnilbiswas/)

---

\<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

**Built with ❤️ using Python, Streamlit & Google Gemini AI**

\</div>
