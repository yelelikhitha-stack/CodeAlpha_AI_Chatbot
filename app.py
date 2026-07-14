from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Chatbot responses
responses = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi! Welcome to AI Chatbot.",
    "what is cloud computing": "Cloud computing provides computing services like storage, servers, and databases over the internet.",
    "what is python": "Python is a high-level programming language used for web development, AI, and data science.",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day."
}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower()

    reply = responses.get(
        user_message,
        "Sorry, I don't understand. Please ask another question."
    )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)