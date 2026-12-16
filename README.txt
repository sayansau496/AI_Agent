SIMPLE AI AGENT - Python + Google Gemini
Needs Python 3.10 or later.

1. Open a terminal in this SimpleAIAgent folder.
2. (Optional) Create and activate a virtual environment:
     python -m venv .venv
     .venv\Scripts\activate          (Windows)
     source .venv/bin/activate       (macOS / Linux)
3. Install the libraries:
     python -m pip install -r requirements.txt
4. Get a key from https://aistudio.google.com/apikey and put it in the .env file:
     GEMINI_API_KEY=your_key
5. Run:
     python main.py

If you get "Model not found", change MODEL in agent.py.
Never share your .env file after adding your real key.
