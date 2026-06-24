"""Inicialização web e terminal do chatbot CelebraForm."""

from __future__ import annotations

import argparse

from flask import Flask, jsonify, render_template, request

from src.chatbot import CelebraFormBot


bot = CelebraFormBot()
app = Flask(__name__)


@app.get("/")
def index():
    return render_template(
        "index.html",
        total_intents=bot.total_intents,
        total_training_phrases=bot.total_training_phrases,
    )


@app.post("/api/chat")
def chat():
    body = request.get_json(silent=True) or {}
    message = body.get("message", "")
    if not isinstance(message, str):
        return jsonify({"error": "O campo 'message' deve ser um texto."}), 400
    if len(message) > 500:
        return jsonify({"error": "Envie uma mensagem com até 500 caracteres."}), 400
    return jsonify(bot.respond(message))


@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "company": bot.data["metadata"]["company"],
        "intents": bot.total_intents,
        "training_phrases": bot.total_training_phrases,
    })


def run_cli() -> None:
    print("CelebraForm Bot — digite 'sair' para encerrar.\n")
    while True:
        message = input("Você: ").strip()
        if message.lower() in {"sair", "exit", "quit"}:
            print("Bot: Até logo!")
            break
        response = bot.respond(message)
        print(f"Bot: {response['answer']}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Chatbot FAQ da CelebraForm")
    parser.add_argument("--cli", action="store_true", help="Executa a conversa no terminal")
    args = parser.parse_args()

    if args.cli:
        run_cli()
    else:
        app.run(host="127.0.0.1", port=5000, debug=True)
