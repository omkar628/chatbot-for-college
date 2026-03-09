from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from rag.rag_pipeline import ask_question

load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data["message"]

    answer = ask_question(user_message)

    return jsonify({"response": answer})

if __name__ == "__main__":
    app.run(debug=True)