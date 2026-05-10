// ============================================================
// chat.js – Nova AI Chatbot Frontend Logic
// Handles: send/receive messages, typing animation, UI state
// ============================================================

// ── State ────────────────────────────────────────────────────
let chatOpen    = false;   // Is the chat window visible?
let isSending   = false;   // Is a message being processed?
let messageCount = 0;      // For timestamping messages

// ── DOM References ───────────────────────────────────────────
const chatWindow      = document.getElementById('chatWindow');
const chatToggle      = document.getElementById('chatToggle');
const chatMessages    = document.getElementById('chatMessages');
const userInput       = document.getElementById('userInput');
const sendBtn         = document.getElementById('sendBtn');
const typingIndicator = document.getElementById('typingIndicator');


// ── Toggle Chat Open / Close ─────────────────────────────────
function toggleChat() {
  chatOpen = !chatOpen;

  if (chatOpen) {
    chatWindow.classList.add('active');
    chatToggle.classList.add('open');
    chatToggle.querySelector('.toggle-icon-open').classList.add('d-none');
    chatToggle.querySelector('.toggle-icon-close').classList.remove('d-none');
    // Focus input after animation
    setTimeout(() => userInput.focus(), 300);
    scrollToBottom();
  } else {
    chatWindow.classList.remove('active');
    chatToggle.classList.remove('open');
    chatToggle.querySelector('.toggle-icon-open').classList.remove('d-none');
    chatToggle.querySelector('.toggle-icon-close').classList.add('d-none');
  }
}

// Open chat (called from landing page buttons)
function openChat() {
  if (!chatOpen) toggleChat();
}

// ── Quick Ask from Landing Page ───────────────────────────────
function quickAsk(message) {
  openChat();
  // Small delay to let the chat window open first
  setTimeout(() => {
    userInput.value = message;
    sendMessage();
  }, 400);
}

// ── Send Quick Chip (from welcome message) ───────────────────
function sendQuick(message) {
  userInput.value = message;
  sendMessage();
}


// ── Send Message ─────────────────────────────────────────────
async function sendMessage() {
  const message = userInput.value.trim();

  // Don't send empty messages or while waiting for a reply
  if (!message || isSending) return;

  // ── Add user message to chat ─────────────────────────────
  addMessage(message, 'user');
  userInput.value = '';
  isSending = true;
  sendBtn.disabled = true;

  // ── Show typing animation ────────────────────────────────
  showTyping();

  try {
    // ── Call the Flask /api/chat endpoint ────────────────
    const response = await fetch('/api/chat', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify({ message: message }),
    });

    if (!response.ok) {
      throw new Error(`Server error: ${response.status}`);
    }

    const data = await response.json();

    // Small artificial delay so typing feels natural (0.8–1.5s)
    await sleep(800 + Math.random() * 700);

    // ── Hide typing and show bot reply ───────────────────
    hideTyping();
    addMessage(data.reply, 'bot');

  } catch (error) {
    console.error('Chat error:', error);
    hideTyping();
    addMessage(
      "⚠️ Oops! I'm having trouble connecting right now. Please try again in a moment.",
      'bot'
    );
  } finally {
    isSending = false;
    sendBtn.disabled = false;
    userInput.focus();
  }
}


// ── Add Message Bubble ───────────────────────────────────────
function addMessage(text, sender) {
  messageCount++;
  const isBot  = sender === 'bot';
  const time   = getCurrentTime();

  // Format text: convert **bold** and \n to HTML
  const formatted = formatText(text);

  const row = document.createElement('div');
  row.className = `msg-row ${isBot ? 'bot-row' : 'user-row'}`;

  if (isBot) {
    row.innerHTML = `
      <div class="bot-avatar-xs"><i class="bi bi-robot"></i></div>
      <div class="msg-bubble bot-bubble">
        ${formatted}
        <div class="msg-time">${time}</div>
      </div>`;
  } else {
    row.innerHTML = `
      <div class="msg-bubble user-bubble">
        ${formatted}
        <div class="msg-time">${time}</div>
      </div>`;
  }

  chatMessages.appendChild(row);
  scrollToBottom();
}


// ── Format Text (Markdown-lite) ──────────────────────────────
function formatText(text) {
  return text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')   // **bold**
    .replace(/\*(.*?)\*/g,     '<em>$1</em>')            // *italic*
    .replace(/\n/g,            '<br>');                  // newlines
}


// ── Typing Indicator ─────────────────────────────────────────
function showTyping() {
  typingIndicator.classList.remove('d-none');
  scrollToBottom();
}

function hideTyping() {
  typingIndicator.classList.add('d-none');
}


// ── Scroll to Bottom of Messages ─────────────────────────────
function scrollToBottom() {
  setTimeout(() => {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }, 50);
}


// ── Clear Chat ────────────────────────────────────────────────
function clearChat() {
  // Remove all messages except the welcome message
  const allRows = chatMessages.querySelectorAll('.msg-row:not(#welcomeMsg)');
  allRows.forEach(row => row.remove());
  messageCount = 0;
}


// ── Utility: Get Current Time ─────────────────────────────────
function getCurrentTime() {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

// ── Utility: Sleep (async delay) ──────────────────────────────
function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}


// ── Keyboard: Enter to Send ───────────────────────────────────
userInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// ── Auto-resize input on typing ───────────────────────────────
userInput.addEventListener('input', () => {
  // Re-enable send button when user types
  sendBtn.disabled = userInput.value.trim() === '';
});

// Initialize send button state
sendBtn.disabled = false;
