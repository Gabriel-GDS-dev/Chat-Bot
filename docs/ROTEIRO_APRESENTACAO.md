# Roteiro de apresentação (5 a 7 minutos)

## Slide 1 — Problema

“Comissões de formatura têm muitas dúvidas repetidas: valores, pacotes, convidados e pagamento. Nosso projeto cria um atendimento inicial conversacional para esse cenário.”

## Slide 2 — Solução

Apresente o CelebraForm Bot e mostre a interface web. Explique que a empresa é fictícia e que o objetivo é demonstrar IA aplicada a atendimento.

## Slide 3 — Dataset próprio

Mostre rapidamente `data/intents.json`. Destaque que cada intenção tem várias maneiras de perguntar a mesma coisa. Cite exemplos: preço, parcelamento, fotos e suporte humano.

## Slide 4 — Inteligência artificial / PLN

Use este fluxo:

```text
Pergunta → limpeza do texto → stemming → Naive Bayes → confiança → resposta
```

Explique em uma frase: “O Naive Bayes aprende quais palavras aparecem com mais frequência em cada tipo de pergunta.”

## Slide 5 — Demonstração ao vivo

Faça três perguntas no navegador:

1. “Quais pacotes vocês oferecem?”
2. “Aceitam PIX para pagamento?”
3. “Qual é a receita de pão de queijo?”

Na terceira, destaque a resposta de contingência. Isso demonstra que o bot não tenta responder assuntos fora do FAQ.

## Slide 6 — Arquitetura

Explique brevemente: JSON para os dados, Python + NLTK no processamento e treinamento, Flask como API, HTML/CSS/JavaScript na interface. Mostre também que existe um endpoint de saúde e testes automatizados.

## Slide 7 — Limitações e futuro

Reconheça que o dataset é reduzido e que o bot é um atendimento inicial. Sugira integração com WhatsApp/Telegram, painel de atualização de FAQ e modelos pré-treinados em português.

## Perguntas que podem surgir

**Por que usar Naive Bayes?** É simples, rápido, explicável e adequado para a classificação inicial de textos curtos com um dataset pequeno.

**O bot usa inteligência artificial?** Sim. Ele é treinado com exemplos rotulados e prediz a intenção de uma nova mensagem; não funciona apenas com `if/else` de palavras exatas.

**Como evitar respostas erradas?** A resposta só é dada quando há confiança suficiente. Perguntas fora do domínio recebem uma mensagem de encaminhamento.
