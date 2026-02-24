from flask import Flask, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Value Bets</title>
    <style>
        body { font-family: Arial; background:#111; color:white; }
        table { width:100%; border-collapse: collapse; }
        th, td { padding:10px; text-align:center; }
        tr:nth-child(even){ background:#222; }
        .value { background-color: green; font-weight:bold; }
    </style>
</head>
<body>
    <h2>All Matches</h2>
    <table border="1">
        <tr>
            <th>Match</th>
            <th>Probability %</th>
        </tr>
        {% for match in matches %}
        <tr class="{{ 'value' if match.prob >= 80 else '' }}">
            <td>{{ match.name }}</td>
            <td>{{ match.prob }}%</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def home():
    # ΠΡΟΣΩΡΙΝΑ demo data
    matches = [
        {"name": "Team A vs Team B", "prob": 75},
        {"name": "Team C vs Team D", "prob": 82},
        {"name": "Team E vs Team F", "prob": 90},
        {"name": "Team G vs Team H", "prob": 60},
    ]
    return render_template_string(HTML, matches=matches)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
