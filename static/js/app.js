const messages = document.querySelector('#chat-messages');
const form = document.querySelector('#chat-form');
const input = document.querySelector('#message-input');
const sendButton = document.querySelector('#send-button');
const suggestions = document.querySelector('#suggestions');
const clearButton = document.querySelector('#clear-button');

function addMessage(text, author) {
  const article = document.createElement('article');
  article.className = `message ${author}-message`;
  const paragraph = document.createElement('p');
  paragraph.textContent = text;
  article.append(paragraph);
  messages.append(article);
  messages.scrollTop = messages.scrollHeight;
  return article;
}

function showTyping() {
  const typing = document.createElement('article');
  typing.className = 'message bot-message typing';
  typing.setAttribute('aria-label', 'O assistente está digitando');
  typing.innerHTML = '<i></i><i></i><i></i>';
  messages.append(typing);
  messages.scrollTop = messages.scrollHeight;
  return typing;
}

function setSuggestions(items) {
  suggestions.replaceChildren();
  items.forEach((item) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = item;
    button.addEventListener('click', () => sendMessage(item));
    suggestions.append(button);
  });
}

async function sendMessage(message) {
  const content = message.trim();
  if (!content || sendButton.disabled) return;

  addMessage(content, 'user');
  input.value = '';
  input.focus();
  sendButton.disabled = true;
  const typing = showTyping();

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: content })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Não foi possível enviar a mensagem.');
    typing.remove();
    addMessage(data.answer, 'bot');
    setSuggestions(data.suggestions || []);
  } catch (error) {
    typing.remove();
    addMessage('Tive um pequeno problema de conexão. Tente enviar sua pergunta novamente.', 'bot');
  } finally {
    sendButton.disabled = false;
  }
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  sendMessage(input.value);
});

suggestions.querySelectorAll('button').forEach((button) => {
  button.addEventListener('click', () => sendMessage(button.textContent));
});

clearButton.addEventListener('click', () => {
  messages.replaceChildren();
  addMessage('Conversa reiniciada. Como posso ajudar com a formatura da sua turma?', 'bot');
  setSuggestions(['Quais pacotes vocês oferecem?', 'Como funciona o pagamento?', 'Quero solicitar um orçamento']);
  input.focus();
});
