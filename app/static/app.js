const form = document.getElementById('chat-form');
const input = document.getElementById('message');
const send = document.getElementById('send');
const messagesEl = document.getElementById('messages');
const welcome = document.getElementById('welcome');
const history = [];\n\n// Confirm the backend is reachable and label the current operating mode.\nfetch('/api/health').then(r => r.json()).then(data => {\n  const status = document.querySelector('.top-status');\n  if (status) status.innerHTML = '<span class="status-dot"></span> ' + (data.mode === 'ai' ? 'AI CONNECTED' : 'FREE DEMO MODE');\n}).catch(() => {\n  const status = document.querySelector('.top-status');\n  if (status) status.textContent = 'CONNECTING…';\n});

function addMessage(role, content, isError = false) {
  welcome.classList.add('hidden');
  const item = document.createElement('div');
  item.className = `message ${role}${isError ? ' error' : ''}`;
  item.textContent = content;
  messagesEl.appendChild(item);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return item;
}

async function sendMessage(message) {
  const clean = message.trim();
  if (!clean || send.disabled) return;
  addMessage('user', clean);
  input.value = '';
  input.style.height = 'auto';
  send.disabled = true;
  const typing = addMessage('assistant', 'Jarvis is thinking…');
  typing.classList.add('typing');
  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: clean, history })
    });
    const data = await response.json();
    typing.remove();
    if (!response.ok) throw new Error(data.detail || 'Something went wrong.');
    addMessage('assistant', data.reply);
    history.push({ role: 'user', content: clean }, { role: 'assistant', content: data.reply });
    if (history.length > 20) history.splice(0, history.length - 20);
  } catch (error) {
    typing.remove();
    addMessage('assistant', error.message || 'Could not reach Jarvis. Please try again.', true);
  } finally {
    send.disabled = false;
    input.focus();
  }
}

form.addEventListener('submit', event => {
  event.preventDefault();
  sendMessage(input.value);
});
input.addEventListener('input', () => {
  input.style.height = 'auto';
  input.style.height = `${Math.min(input.scrollHeight, 160)}px`;
});
input.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
document.querySelectorAll('.suggestion').forEach(button => {
  button.addEventListener('click', () => sendMessage(button.dataset.prompt || ''));
});
document.getElementById('new-chat').addEventListener('click', () => {
  history.length = 0;
  messagesEl.replaceChildren();
  welcome.classList.remove('hidden');
  input.focus();
});
