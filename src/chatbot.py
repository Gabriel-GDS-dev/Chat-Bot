"""Núcleo de PLN do chatbot CelebraForm.

O classificador é treinado a cada inicialização com frases presentes no
dataset. Não exige download de corpora do NLTK: usa tokenização baseada em
expressões regulares e o stemmer português já distribuído com a biblioteca.
"""

from __future__ import annotations

import json
import math
import random
import re
import unicodedata
from pathlib import Path
from typing import Any

from nltk import NaiveBayesClassifier
from nltk.stem.snowball import PortugueseStemmer
from nltk.tokenize import wordpunct_tokenize


STOPWORDS = {
    "a", "ao", "aos", "as", "com", "da", "das", "de", "do", "dos",
    "e", "em", "eu", "ela", "ele", "essa", "esse", "esta", "este",
    "me", "minha", "meu", "na", "nas", "no", "nos", "o", "os", "ou",
    "para", "por", "pra", "que", "se", "sua", "seu", "tem", "um", "uma",
    "voces", "voces", "voce", "isso", "como", "qual", "quais", "ser", "sao",
    "da", "ta", "tudo", "bem", "preciso", "gostaria", "queria"
}

# Termos equivalentes que aparecem com frequência no domínio de atendimento.
SYNONYMS = {
    "custa": "preco", "custo": "preco", "valor": "preco", "valores": "preco",
    "orcamento": "preco", "parcelas": "parcela", "parcelar": "parcela",
    "pagar": "pagamento", "pago": "pagamento", "pague": "pagamento",
    "festa": "baile", "salao": "local", "espaco": "local",
    "fotografia": "foto", "fotografias": "foto", "fotografico": "foto",
    "atendente": "suporte", "consultor": "suporte", "pessoa": "suporte",
    "cancelar": "cancelamento", "desistir": "cancelamento",
    "marcar": "agendamento", "agendar": "agendamento",
}


class CelebraFormBot:
    """Classifica perguntas em intenções e devolve uma resposta do FAQ."""

    FALLBACK = (
        "Ainda não consegui entender essa dúvida. Posso ajudar com pacotes, "
        "orçamento, pagamentos, contrato, eventos ou atendimento humano."
    )

    def __init__(self, dataset_path: str | Path | None = None) -> None:
        default_path = Path(__file__).resolve().parents[1] / "data" / "intents.json"
        self.dataset_path = Path(dataset_path) if dataset_path else default_path
        self.stemmer = PortugueseStemmer()
        self.data = self._load_dataset()
        self.intents = {item["tag"]: item for item in self.data["intents"]}
        self.pattern_tokens: list[tuple[str, set[str]]] = []
        self.vocabulary: set[str] = set()
        self.classifier: NaiveBayesClassifier | None = None
        self.train()

    def _load_dataset(self) -> dict[str, Any]:
        with self.dataset_path.open(encoding="utf-8") as file:
            data = json.load(file)
        if not data.get("intents"):
            raise ValueError("O dataset precisa conter ao menos uma intenção.")
        return data

    @staticmethod
    def _normalize(text: str) -> str:
        decomposed = unicodedata.normalize("NFD", text.lower())
        return "".join(char for char in decomposed if unicodedata.category(char) != "Mn")

    def preprocess(self, text: str) -> list[str]:
        """Converte texto livre em radicais relevantes para a classificação."""
        normalized = self._normalize(text)
        raw_tokens = wordpunct_tokenize(normalized)
        tokens: list[str] = []
        for raw in raw_tokens:
            word = re.sub(r"[^a-z0-9]", "", raw)
            if not word or word in STOPWORDS or len(word) == 1:
                continue
            word = SYNONYMS.get(word, word)
            tokens.append(self.stemmer.stem(word))
        return tokens

    def _features(self, tokens: list[str]) -> dict[str, bool]:
        token_set = set(tokens)
        return {f"contains({word})": word in token_set for word in self.vocabulary}

    def train(self) -> None:
        """Monta exemplos de treinamento e ajusta o classificador Naive Bayes."""
        examples: list[tuple[list[str], str]] = []
        for intent in self.data["intents"]:
            for pattern in intent["patterns"]:
                tokens = self.preprocess(pattern)
                if tokens:
                    examples.append((tokens, intent["tag"]))
                    self.pattern_tokens.append((intent["tag"], set(tokens)))
                    self.vocabulary.update(tokens)

        if not examples:
            raise ValueError("Não há frases válidas para treinar o chatbot.")

        training_set = [(self._features(tokens), tag) for tokens, tag in examples]
        self.classifier = NaiveBayesClassifier.train(training_set)

    def _lexical_confidence(self, query_tokens: list[str], predicted_tag: str) -> float:
        """Mede a proximidade da pergunta com exemplos daquela intenção."""
        query = set(query_tokens)
        if not query:
            return 0.0
        scores = []
        for tag, pattern in self.pattern_tokens:
            if tag == predicted_tag and pattern:
                overlap = len(query & pattern)
                scores.append(overlap / math.sqrt(len(query) * len(pattern)))
        return max(scores, default=0.0)

    def _fallback_payload(self) -> dict[str, Any]:
        return {
            "answer": self.FALLBACK,
            "intent": "fallback",
            "confidence": 0.0,
            "suggestions": [
                "Quais pacotes vocês oferecem?",
                "Como funciona o pagamento?",
                "Quero falar com um atendente"
            ]
        }

    def respond(self, message: str) -> dict[str, Any]:
        """Gera uma resposta estruturada para uma mensagem do usuário."""
        if not isinstance(message, str) or not message.strip():
            return self._fallback_payload()

        tokens = self.preprocess(message)
        if not tokens or self.classifier is None:
            return self._fallback_payload()

        features = self._features(tokens)
        probabilities = self.classifier.prob_classify(features)
        tag = probabilities.max()
        bayes_confidence = probabilities.prob(tag)
        lexical_confidence = self._lexical_confidence(tokens, tag)

        # A combinação evita respostas arbitrárias para assuntos não cobertos.
        confidence = round((bayes_confidence * 0.45) + (lexical_confidence * 0.55), 2)
        if lexical_confidence < 0.28 or confidence < 0.40:
            return self._fallback_payload()

        intent = self.intents[tag]
        return {
            "answer": random.choice(intent["responses"]),
            "intent": tag,
            "intent_name": intent["name"],
            "confidence": confidence,
            "suggestions": intent.get("suggestions", [])
        }

    @property
    def total_intents(self) -> int:
        return len(self.intents)

    @property
    def total_training_phrases(self) -> int:
        return len(self.pattern_tokens)
