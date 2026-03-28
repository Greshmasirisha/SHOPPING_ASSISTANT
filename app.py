from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# 👇 Chatbot logic
def chatbot_response(user_msg):
    user_msg = user_msg.lower()

    if "hi" in user_msg or "hello" in user_msg:
        return "Hello! 😊 What do you want? Dresses, shoes, or mobiles?"

    elif "dress" in user_msg:
        return "👗 Casual Dress, Party Wear, Long Gown"

    elif "shoes" in user_msg:
        return "👟 Sneakers, 👠 Heels, 🩴 Flats"

    elif "mobile" in user_msg:
        return "📱 iPhone, Samsung, OnePlus"

    else:
        return "Sorry 😅 Try dress, shoes, or mobile"


# 👇 Home page
@app.route("/")
def home():
    return render_template("index.html")


# 👇 Chat API
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    reply = chatbot_response(user_message)
    return jsonify({"reply": reply})


# 👇 Run server
if __name__ == "__main__":
    app.run(debug=True)