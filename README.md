# AI Code Review Assistant

A beginner-friendly web app that reviews pasted source code and reports common quality and security patterns.

## Features
- Python, JavaScript, and Java review modes
- Quality score out of 100
- Findings grouped by severity (high, medium, low)
- Line numbers where available
- Improvement suggestions
- Responsive Flask web interface

## Important note
This starter project uses **rule-based static analysis**. It is an AI-style code review demo, but it does not call an external AI model or guarantee that code is correct or secure. It may miss issues and may flag patterns that are acceptable in your project. Always run tests and manually inspect the output.

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Download and extract this repository ZIP.
3. Open the extracted `ai-code-review-system` folder in VS Code.
4. Open Terminal → New Terminal.
5. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

6. Activate it:

   ```bash
   .venv\\Scripts\\activate
   ```

7. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

8. Start the app:

   ```bash
   python app.py
   ```

9. Open http://127.0.0.1:5000 in your browser.

## Upload to GitHub
1. Sign in to GitHub and create a new **public** repository named `ai-code-review-system`.
2. Extract this ZIP file.
3. In VS Code, open the extracted folder.
4. Open the terminal and run:

   ```bash
   git init
   git add .
   git commit -m "Initial AI code review assistant"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/ai-code-review-system.git
   git push -u origin main
   ```

5. Replace `YOUR-USERNAME` with your GitHub username.

## Project structure

```text
ai-code-review-system/
├── app.py
├── review_engine.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Possible future improvements
- Connect an LLM API for natural-language explanations
- Add file upload and downloadable review reports
- Add unit-test generation
- Add support for more programming languages
