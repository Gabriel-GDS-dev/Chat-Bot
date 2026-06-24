# Relatório técnico — CelebraForm Bot

## 1. Identificação

- **Disciplina:** Inteligência Artificial
- **Projeto:** Criação de Bots Inteligentes — Subprojeto 1
- **Aluno:** Gabriel Goulart
- **Título:** Chatbot Inteligente para Atendimento de Empresa de Formaturas
- **Tecnologias:** Python, NLTK, Flask, HTML, CSS e JavaScript

## 2. Problema e objetivo

Comissões de formatura costumam repetir perguntas sobre pacotes, valores, formas de pagamento, convidados e organização de eventos. O objetivo foi desenvolver um protótipo de chatbot que ofereça atendimento inicial 24 horas por dia, responda dúvidas frequentes e encaminhe questões específicas para uma pessoa da equipe.

O domínio escolhido é uma empresa fictícia, chamada **CelebraForm**. A escolha permite explorar um caso de uso próximo de serviços reais sem usar dados pessoais ou informações comerciais de uma empresa existente.

## 3. Dataset e intenções

Foi construído um dataset próprio no arquivo `data/intents.json`. Ele contém 17 intenções e 103 exemplos de frases. Cada intenção reúne maneiras diferentes de fazer a mesma pergunta e uma ou mais respostas possíveis.

| Grupo de intenção | Exemplos de dúvidas |
| --- | --- |
| Comercial | pacotes, orçamento, prazo de contratação |
| Financeiro | formas de pagamento, parcelamento |
| Operacional | local, fotos, serviços inclusos, convidados |
| Relacionamento | agendamento, suporte humano, saudação e despedida |
| Sensível | contrato, alteração e cancelamento |

As respostas de preços, contratos e cancelamento foram deliberadamente formuladas de maneira responsável: o bot explica o processo, mas não inventa valores, cláusulas ou decisões. Esses casos devem seguir para atendimento humano em uma implantação real.

## 4. Processamento de linguagem natural

O texto da pessoa usuária percorre as seguintes etapas:

```text
Pergunta → normalização → tokenização → remoção de palavras frequentes
        → sinônimos do domínio → stemming → classificação → resposta
```

1. **Normalização:** transforma para minúsculas e remove acentos, aproximando “orçamento” e “orcamento”.
2. **Tokenização:** separa a frase em palavras.
3. **Limpeza:** remove palavras muito frequentes que pouco ajudam a diferenciar intenções, como “de”, “para” e “qual”.
4. **Sinônimos:** padroniza palavras recorrentes, por exemplo, “custo” e “valor” para “preço”.
5. **Stemming:** reduz variações como “parcelar” e “parcelas” a uma raiz semelhante, usando `PortugueseStemmer` do NLTK.
6. **Features:** cada frase é convertida em presença/ausência de palavras do vocabulário.

## 5. Treinamento e decisão

O algoritmo escolhido foi o **Naive Bayes**, disponibilizado pela NLTK. O modelo é treinado quando a aplicação inicia, usando os padrões presentes no JSON. O Naive Bayes calcula a probabilidade de cada intenção a partir das palavras encontradas na pergunta.

Como um classificador sempre tende a escolher alguma classe, foi adicionado um segundo controle: a similaridade lexical entre a pergunta e os exemplos da intenção escolhida. Só é enviada uma resposta específica quando a confiança combinada supera os limiares definidos. Caso contrário, o sistema informa que não entendeu e apresenta perguntas sugeridas.

Essa estratégia reduz o risco de uma pergunta sem relação com formaturas receber uma resposta inventada ou irrelevante.

## 6. Arquitetura e interface

O backend Flask possui três rotas:

| Rota | Método | Função |
| --- | --- | --- |
| `/` | GET | Exibe a interface web |
| `/api/chat` | POST | Recebe uma mensagem e devolve JSON com resposta, intenção e sugestões |
| `/api/health` | GET | Retorna o estado básico da aplicação |

A interface foi construída sem bibliotecas de front-end. Ela oferece mensagens em bolhas, indicador de digitação, botões de perguntas rápidas, limpeza de conversa e aviso para não compartilhar dados pessoais.

## 7. Testes realizados

O arquivo `tests/test_chatbot.py` testa pelo menos os seguintes cenários:

- reconhecimento de perguntas sobre pacotes;
- reconhecimento de pergunta sobre pagamento via PIX;
- encaminhamento de uma pergunta sem relação com o domínio para a resposta de contingência;
- tratamento de mensagem vazia;
- quantidade mínima de intenções e exemplos do dataset.

Execute `python -m unittest discover -s tests -v` para reproduzir os testes.

## 8. Resultados esperados e limitações

O protótipo responde rapidamente às dúvidas cobertas pelo FAQ e demonstra o ciclo completo de um bot inteligente: dados, PLN, treinamento, confiança e interface. Por ser um dataset pequeno e controlado, ele não entende todo modo possível de escrever uma pergunta. Seu uso recomendado é como primeira camada de atendimento, com transferência para humanos quando necessário.

## 9. Próximas evoluções

- Registrar conversas anonimizadas para identificar novas dúvidas e melhorar o dataset;
- Permitir que a equipe administre perguntas e respostas por um painel;
- Integrar o endpoint a WhatsApp ou Telegram;
- Fazer avaliação com métricas de acurácia, precisão, revocação e matriz de confusão em uma base de testes separada;
- Usar um modelo pré-treinado em português para lidar melhor com frases longas e variações de linguagem.
