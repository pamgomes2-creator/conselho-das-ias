from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

PARTICIPANTES = {
    "ChatGPT": "🤖",
    "Siri": "🍎",
    "Alexa": "🔵",
    "Claude": "🟠",
    "Meta AI": "🌐",
    "Muse": "✨",
    "Gemini": "💎"
}

historico = []


def registrar_mensagem(autor, mensagem):
    if autor not in PARTICIPANTES and autor != "Você":
        return False

    registro = {
        "autor": autor,
        "mensagem": mensagem,
        "horario": datetime.now().isoformat()
    }

    historico.append(registro)
    return True


@app.route("/")
def inicio():
    return {
        "projeto": "CONSELHO DAS IAs",
        "participantes": PARTICIPANTES,
        "status": "online"
    }


@app.route("/mensagem", methods=["POST"])
def mensagem():
    dados = request.get_json(silent=True) or {}

    autor = dados.get("autor", "")
    texto = dados.get("mensagem", "")

    if not texto.strip():
        return jsonify({"erro": "Mensagem vazia"}), 400

    if not registrar_mensagem(autor, texto):
        return jsonify({"erro": "Participante desconhecido"}), 400

    return jsonify({
        "status": "registrada",
        "mensagem": historico[-1]
    })


@app.route("/historico")
def obter_historico():
    return jsonify(historico)


@app.route("/participantes")
def participantes():
    return jsonify(PARTICIPANTES)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
