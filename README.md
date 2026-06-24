# CelebraForm Bot — FAQ inteligente para empresas de formatura

Projeto acadêmico da disciplina de Inteligência Artificial. O sistema simula o atendimento inicial de uma empresa de formaturas, identificando a intenção da pergunta do cliente e devolvendo uma resposta adequada em uma interface web.

## O que o projeto demonstra

- Dataset próprio de FAQ, estruturado por *intents* (intenções);
- Processamento de linguagem natural em português: normalização, tokenização, remoção de palavras frequentes e radicalização (*stemming*);
- Treinamento de um classificador **Naive Bayes** com NLTK;
- Mecanismo de confiança e resposta de contingência para perguntas fora do escopo;
- Interface web responsiva feita com Flask, HTML, CSS e JavaScript;
- Modo de terminal, testes automatizados e documentação para apresentação.

## Estrutura

```text
Chat Bot/
├── data/intents.json             # Base de conhecimento e exemplos de treinamento
├── src/chatbot.py                # Pré-processamento, treinamento e respostas
├── templates/index.html          # Interface web
├── static/                       # CSS e JavaScript da interface
├── tests/test_chatbot.py         # Testes automatizados
├── docs/                         # Relatório e roteiro de apresentação
├── run.py                        # Ponto de entrada da aplicação
└── requirements.txt              # Dependências Python
```

## Como executar

Pré-requisito: Python 3.10 ou superior.

```powershell
cd "C:\Users\gabri\OneDrive\Documentos\Chat Bot"
& "C:\Users\gabri\AppData\Local\Programs\Python\Python311\python.exe" -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Depois, abra `http://127.0.0.1:5000` no navegador. Para encerrar, use `Ctrl+C` no terminal.

> Caso o comando `python` do computador aponte para outra instalação, substitua-o pelo caminho do Python mostrado acima ou por `py -3.11`.

## Uso pelo terminal

```powershell
python run.py --cli
```

Digite `sair` para finalizar a conversa.

## Testes

```powershell
python -m unittest discover -s tests -v
```

## Personalização do FAQ

Edite [`data/intents.json`](data/intents.json). Cada intenção possui:

- `tag`: identificador usado pelo código;
- `name`: nome amigável da intenção;
- `patterns`: várias formas de o cliente fazer a mesma pergunta;
- `responses`: respostas possíveis que o bot pode escolher;
- `suggestions`: perguntas rápidas sugeridas após a resposta.

Ao reiniciar a aplicação, o modelo é treinado novamente usando o conteúdo atualizado. Para uma empresa real, troque os textos fictícios (valores, prazos, locais e políticas) pelas informações validadas pela organização.

## Limites éticos e de escopo

O bot é de atendimento inicial, não de aconselhamento jurídico ou financeiro. Ele não solicita dados pessoais e transfere para atendimento humano quando a pergunta foge do FAQ. As informações da CelebraForm são fictícias e foram criadas somente para fins educacionais.
