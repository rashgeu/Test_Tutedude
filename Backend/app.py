from flask import Flask, request
import pymongo
import os
from dotenv import load_dotenv

load_dotenv()
Mongo_URI = os.getenv("Mongo_URI")

client = pymongo.MongoClient(Mongo_URI)
db = client.tutedude
collection = db["Tutedude_Test"]

app = Flask(__name__)




@app.route('/api')
def api():
    Data = {
        "name": "Rishabh",
        "age": 22,
        "city": "Boston"
    }
    return Data

@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    data = request.get_json()
    collection.insert_one({"Item": data})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6000, debug=True)