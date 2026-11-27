import ast
import re

def review_code(code, language="python"):
    issues, suggestions = [], []
    lines = code.splitlines()
    lang = language.lower()

    def add(severity, title, detail, line=None):
        issues.append({"severity": severity, "title": title, "detail": detail, "line": line})

    if not code.strip():
        return {"score": 0, "summary": "No code was provided.", "issues": [], "suggestions": []}

    # Language-independent checks
    for number, line in enumerate(lines, 1):
        if len(line) > 100:
            add("low", "Long line", "Consider breaking this line into smaller, readable pieces.", number)
        if re.search(r"(password|api_key|secret)\s*=\s*['\"][^'\"]+['\"]", line, re.I):
            add("high", "Possible hard-coded secret", "Do not store passwords, API keys, or secrets directly in source code. Use environment variables.", number)
        if "TODO" in line or "FIXME" in line:
            add("low", "Pending work marker", "Resolve this TODO/FIXME before considering the code complete.", number)

    if lang == "python":
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler) and node.type is None:
                    add("medium", "Bare except clause", "Catch specific exceptions so unexpected errors are not hidden.", node.lineno)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "eval":
                    add("high", "Use of eval()", "eval() can execute arbitrary input. Prefer a safe parser or explicit logic.", node.lineno)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
                    # Informational only; avoid flooding for every print.
                    pass
            if not any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) for n in ast.walk(tree)):
                suggestions.append("Consider organizing repeated logic into functions.")
        except SyntaxError as exc:
            add("high", "Python syntax error", f"{exc.msg}. Check the syntax near this location.", exc.lineno)

        if "==" in code and re.search(r"\bif\s+\w+\s*==\s*True\b", code):
            add("low", "Comparison with True", "Use `if condition:` instead of `if condition == True:`.")
        if "import *" in code:
            add("medium", "Wildcard import", "Import only the names you need to avoid namespace conflicts.")

    elif lang in ("javascript", "js"):
        if re.search(r"\beval\s*\(", code):
            add("high", "Use of eval()", "Avoid eval() because it can execute untrusted code.")
        if re.search(r"\bvar\s+", code):
            add("low", "Prefer let or const", "Use `const` by default and `let` when reassignment is needed.")
        if "==" in code and "===" not in code:
            add("low", "Loose equality", "Prefer `===` when you want strict type-safe comparison.")
        if re.search(r"console\.log\s*\(", code):
            suggestions.append("Remove or replace debug console.log statements before production.")

    elif lang in ("java",):
        if "System.out.println" in code:
            suggestions.append("Consider using a logging framework instead of console output in production.")
        if re.search(r"\bcatch\s*\(\s*Exception\b", code):
            add("medium", "Broad exception handling", "Catch the specific exception types your code can handle.")

    if not issues:
        suggestions.append("No common issues were detected by the built-in checks. Still test edge cases and review security.")
    suggestions.extend([
        "Add tests for normal inputs, boundary values, and invalid inputs.",
        "Use clear variable and function names, and document non-obvious logic."
    ])

    weights = {"high": 20, "medium": 10, "low": 4}
    score = max(0, 100 - sum(weights[i["severity"]] for i in issues))
    summary = ("Good starting point: no high-risk patterns were detected." if score >= 85
               else "Review the findings below and address high-severity issues first.")
    return {"score": score, "summary": summary, "issues": issues, "suggestions": suggestions}
