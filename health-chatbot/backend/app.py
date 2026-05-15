from flask import Flask, request, jsonify
from flask_cors import CORS
from llm import get_llm_response
from safety import is_safe_input, safe_output

app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")

    if not is_safe_input(user_input):
        return jsonify({
            "response": "This type of question is not supported for safety reasons. Please consult a professional."
        })

    response = get_llm_response(user_input)
    response = safe_output(response)

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)