# Prompt Perfector

Prompt Perfector is an AI-powered tool that enhances user prompts to ensure AI understands exactly what the user wants. By analyzing the core idea, audience, and desired output format, it generates a perfect prompt, resulting in accurate and useful AI responses.

## Features
- Enhances vague or random prompts into clear, structured prompts
- Considers audience and output format
- Works with any AI model that takes text prompts
- Easy to use and integrate

## Installation
1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Prompt-Perfector.git
cd Prompt-Perfector
```

## Run locally

1. Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Create a `.env` file in the project root and add your Gemini API key (see `.env.example`):

```
GEMINI_API_KEY=sk-...your_key_here...
```

3. Start the Flask app:

```bash
python3 app.py
```

4. Open http://127.0.0.1:5000 in your browser.

## Publish to GitHub

1. Initialize a new git repository (if not already):

```bash
git init
git add .
git commit -m "Initial commit - Prompt Perfector"
```

2. Create a new GitHub repository on the website and push:

```bash
git remote add origin https://github.com/YOUR_USERNAME/Prompt-Perfector.git
git branch -M main
git push -u origin main
```

Notes:
- Do NOT commit your `.env` file (it is included in `.gitignore`).
- Add `.env.example` (provided) and replace sensitive keys with placeholders before publishing.
- If you want CI (GitHub Actions) or deployment (Heroku, Vercel), I can add example workflows.