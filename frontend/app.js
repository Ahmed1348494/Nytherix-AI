const form = document.querySelector("#chat-form");
const input = document.querySelector("#prompt");
const chat = document.querySelector("#chat");
const sendButton = form.querySelector("button");
const history = [];

function addMessage(role, text) {
  const item = document.createElement("article");
  item.className = `message ${role}`;
  item.textContent = text;
  chat.appendChild(item);
  chat.scrollTop = chat.scrollHeight;
  return item;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const value = input.value.trim();
  if (!value || sendButton.disabled) return;

  addMessage("user", value);
  input.value = "";
  input.focus();
  sendButton.disabled = true;
  sendButton.textContent = "جارٍ التفكير...";
  const pending = addMessage("assistant", "لحظة، أفكر في إجابة...");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: value, history: history.slice(-12) }),
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "حدث خطأ أثناء الاتصال.");
    }

    pending.textContent = data.reply;
    history.push({ role: "user", content: value });
    history.push({ role: "assistant", content: data.reply });
  } catch (error) {
    pending.textContent = error.message.includes("Failed to fetch")
      ? "لا يمكن الوصول إلى الخادم. تأكد أن خادم Python يعمل."
      : error.message;
  } finally {
    sendButton.disabled = false;
    sendButton.textContent = "إرسال";
    chat.scrollTop = chat.scrollHeight;
  }
});
