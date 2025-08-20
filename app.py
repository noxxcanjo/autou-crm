from flask import Flask, request, jsonify
from flask_cors import CORS
from classifier import classify_email, generate_response
import random

app = Flask(__name__)
CORS(app)

WARNINGS = [
    "Ops! Parece que você não enviou nada. Por favor, digite seu texto.",
    "Hmm... o texto está vazio. Pode escrever algo para processarmos?",
    "Atenção! Não recebemos nenhum conteúdo. Tente novamente."
]

@app.route("/process", methods=["POST"])
def process_email():
    data = request.get_json()
    if not data or "text" not in data or not data["text"].strip():
        return jsonify({"error": random.choice(WARNINGS)}), 400

    email_text = data["text"].strip()
    category = classify_email(email_text)
    response = generate_response(category, email_text)

    extra_responses = [
        "Se precisar, posso analisar outro e-mail!",
        "Estou aqui para ajudar, envie seu próximo texto.",
        "Recebi sua mensagem! Quer tentar outra classificação?"
    ]
    response += " " + random.choice(extra_responses)

    return jsonify({"category": category, "response": response})

@app.route("/", methods=["GET"])
def home():
    return "Servidor rodando. Use POST /process para enviar mensagens."

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
