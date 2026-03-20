"""
FIAP Example - Flask application for CSV upload and display.

This project demonstrates:
- Receiving a CSV file through a web form.
- Reading with encoding fallback (UTF-8, latin1, ISO-8859-1).
- Rendering data into an HTML table.
"""

from flask import Flask, request, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/display', methods=['POST'])
def display_file():
    file = request.files['file']
    if not file:
        return "No file"

    try:
        df = pd.read_csv(file, delimiter=";")
    except UnicodeDecodeError:
        file.seek(0)  
        try:
            df = pd.read_csv(file, encoding='latin1', delimiter=";")
        except UnicodeDecodeError:
            file.seek(0)  
            df = pd.read_csv(file, encoding='ISO-8859-1', delimiter=";")

    return render_template('display.html', tables=[df.to_html(classes='data')], titles=df.columns.values)

if __name__ == '__main__':
    app.run(debug=True)