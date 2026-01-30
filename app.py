from flask import Flask, render_template, request, jsonify
import re
app = Flask(__name__)
def chatbot_response(user_input):
    user_input = user_input.lower()
    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return "Hello! How can I help you?"


        
    elif "how are you" in user_input:
        return "I'm doing well 😊 What about you?"

    elif "your name" in user_input:
        return "I am a rule-based chatbot developed using Python."

    elif "help" in user_input:
        return "You can ask me greetings, my name, or say bye."

    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        return "Goodbye! Have a great day 👋"

    else:
        return "Sorry, I didn’t understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_message = request.json.get("message")
    bot_reply = chatbot_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
