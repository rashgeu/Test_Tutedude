from flask import Flask

app = Flask(__name__)




@app.route('/api')
def api():
    Data = {
        "name": "Rishabh",
        "age": 22,
        "city": "Boston"
    }
    return Data



if __name__ == '__main__':
    app.run(debug=True)