# 🤖 Python Simple AI Agent

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Gemini-orange)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

A simple **Gemini-Powered AI Agent** built with Python that allows users to interact with an AI assistant through a command-line interface (CLI).

Users can ask questions, receive AI-generated responses, and continue conversations through an easy-to-use interactive menu.

## ✨ Features

- 🤖 Gemini-powered AI responses
- 💬 Interactive question-and-answer system
- 🖥️ Simple command-line interface
- 🔄 Ask multiple questions in one session
- ⚠️ Input validation and error handling
- 🚪 Easy exit functionality

## 📁 Project Structure

```text
Python-Simple-AI-Agent/
│
├── main.py
├── agent.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Generative AI
- Command Line Interface (CLI)

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/Python-Simple-AI-Agent.git
```

**2. Navigate to the project directory**

```bash
cd Python-Simple-AI-Agent
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your Gemini API key**

Create a `.env` file and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Make sure your `agent.py` loads this environment variable.

**5. Run the application**

```bash
python main.py
```

## 🚀 Application Menu

```text
===================================
       PYTHON SIMPLE AI AGENT
===================================
1. Ask AI Agent
2. Exit
===================================
Enter your choice:
```

## 💡 How It Works

1. Run the Python application.
2. Select option `1` to ask the AI agent a question.
3. Enter your question.
4. The AI agent processes your query using Gemini.
5. The generated response appears in the terminal.
6. Select option `2` to exit the application.

## 📸 Sample Output

```text
Welcome to Gemini Powered AI Agent!

Enter your choice: 1

Enter your question: What is Artificial Intelligence?

AI Agent is thinking...

AI AGENT RESPONSE:
------------------
Artificial Intelligence is a technology
that enables machines to perform tasks
that typically require human intelligence.
## 📸 Screenshot
<img width="959" height="599" alt="image" src="https://github.com/user-attachments/assets/dd5e33bf-eaac-4d06-b0ce-cd91ce99944a" />

```

## 🔐 Security

- Never upload your Gemini API key to GitHub.
- Keep `.env` inside `.gitignore`.
- Use environment variables to manage API credentials.

Example `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
venv/
.venv/
```

## 🎯 Future Enhancements

- Conversation memory
- Chat history storage
- Web-based user interface
- Voice-based interaction
- Multiple AI model integration
- Document-based question answering

## 👨‍💻 Author

**Sayan Sau**

Python | Artificial Intelligence | Generative AI

## ⭐ Thanks to Mrs Arpita Gupta madam & Mr Amitava Chattapadhay sir (CoE Kolkata)

If you find this project useful, please give it a ⭐ on GitHub!

---

**Built with ❤️ using Python and Google Gemini AI.**
