# save this as server.py

from flask import Flask, request, jsonify

app = Flask(__name__)

# Your custom commands and responses
responses = {
    "what is your name": "I am your custom AI assistant.",
    "hello": "Hi there! How can I help you?",
    "what is the time": "I'm not a clock, but you can check your watch!",
    "I do not have clock": "then buy it for you",
    "bye": "Goodbye! Have a nice day.",
    "what is python": "python is general purpose high level programming language it is used in data science and web development and data engineering field",
    "what is google": "Google is a search engines used to give the information",
    
    "are you mad" : "no i am not mad"
    
}

@app.route("/get-response", methods=["POST"])
def get_response():
    data = request.json
    command = data.get("command", "").lower()

    response = responses.get(command, "Sorry, I don't know that command.")
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(port=5000)
