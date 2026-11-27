from flask import Flask, render_template, request
from review_engine import review_code

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    code = ""
    language = "python"
    if request.method == "POST":
        code = request.form.get("code", "")
        language = request.form.get("language", "python")
        if code.strip():
            result = review_code(code, language)
        else:
            result = {"score": 0, "summary": "Please paste some code to review.",
                      "issues": [], "suggestions": []}
    return render_template("index.html", result=result, code=code, language=language)

if __name__ == "__main__":
    app.run(debug=True)
