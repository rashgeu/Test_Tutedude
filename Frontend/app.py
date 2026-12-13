from flask import Flask, render_template, request
import requests

BACKEND_URL = "http://0.0.0.0:6000"

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    a = request.form.get("Item")
    b = request.form.get("Description")
    requests.post(BACKEND_URL + "/submittodoitem", json={"Item": a, "Description": b})
    return "Form submitted successfully"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6001, debug=True)

