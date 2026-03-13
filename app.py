from flask import Flask, render_template_string, request
from sympy import symbols, diff, sympify

app = Flask(__name__)

x = symbols('x')

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Derivative Calculator</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 50px;
        }
        input {
            padding: 10px;
            width: 300px;
            font-size: 16px;
        }
        button {
            padding: 10px 20px;
            font-size: 16px;
            margin-top: 10px;
            cursor: pointer;
        }
        .result {
            margin-top: 20px;
            background: white;
            color: black;
            padding: 20px;
            border-radius: 10px;
            display: inline-block;
        }
    </style>
</head>
<body>
    <h2>Derivative Calculator</h2>
    <form method="POST">
        <input type="text" name="function" placeholder="Enter function (e.g. x**3 + 2*x)" required>
        <br>
        <button type="submit">Calculate</button>
    </form>

    {% if first %}
    <div class="result">
        <p><strong>First Derivative:</strong> {{ first }}</p>
        <p><strong>Second Derivative:</strong> {{ second }}</p>
        <p><strong>Third Derivative:</strong> {{ third }}</p>
    </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    first = second = third = None

    if request.method == "POST":
        try:
            func = sympify(request.form["function"])
            first = diff(func, x)
            second = diff(first, x)
            third = diff(second, x)
        except:
            first = "Invalid Function"
            second = ""
            third = ""

    return render_template_string(HTML, first=first, second=second, third=third)

if __name__ == "__main__":
    app.run(debug=True)
