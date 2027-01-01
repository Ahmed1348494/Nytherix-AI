const form = document.querySelector("#chat-form");
const input = document.querySelector("#prompt");
const chat = document.querySelector("#chat");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const value = input.value.trim();
  if (!value) return;

  const message = document.createElement("article");
  message.className = "message user";
  message.textContent = value;
  chat.appendChild(message);

  const reply = document.createElement("article");
  reply.className = "message assistant";
  reply.textContent = "وصلت رسالتك! هذه نسخة تجريبية. سنفعّل الردود الذكية بعد ربط واجهة المحادثة بخادم Python بشكل آمن.";
  chat.appendChild(reply);

  input.value = "";
  chat.scrollTop = chat.scrollHeight;
});
