const messagesContainer = document.getElementById("messages-list");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const btnSend = document.getElementById("btn-send");

// Configure Marked.js for markdown
if (window.marked) {
    marked.setOptions({
        breaks: true,
        gfm: true
    });
}

function appendMessage(role, content) {
    const isUser = role === "user";
    const wrapper = document.createElement("div");
    wrapper.className = `message-wrapper ${isUser ? 'user' : 'assistant'}`;

    const parsedContent = window.marked ? marked.parse(content) : content;

    const timeStr = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    wrapper.innerHTML = `
        <div class="avatar-msg">
            <i class="fa-solid ${isUser ? 'fa-user' : 'fa-robot'}"></i>
        </div>
        <div class="message-bubble">
            <div class="msg-author">${isUser ? 'Kamu' : 'TrackMate Mentor'}</div>
            <div class="msg-content">${parsedContent}</div>
            <div class="msg-time">${timeStr}</div>
        </div>
    `;

    messagesContainer.appendChild(wrapper);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function showTypingIndicator() {
    const wrapper = document.createElement("div");
    wrapper.id = "typing-indicator";
    wrapper.className = "message-wrapper assistant";
    wrapper.innerHTML = `
        <div class="avatar-msg"><i class="fa-solid fa-robot"></i></div>
        <div class="message-bubble">
            <div class="msg-author">TrackMate Mentor</div>
            <div class="msg-content"><i class="fa-solid fa-ellipsis fa-beat"></i> Mentor sedang mengetik...</div>
        </div>
    `;
    messagesContainer.appendChild(wrapper);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function removeTypingIndicator() {
    const indicator = document.getElementById("typing-indicator");
    if (indicator) {
        indicator.remove();
    }
}

async function handleSendMessage(messageText) {
    const text = messageText || userInput.value.trim();
    if (!text) return;

    // Append user message to UI
    appendMessage("user", text);
    if (!messageText) userInput.value = "";

    // Show typing animation
    showTypingIndicator();
    btnSend.disabled = true;

    try {
        const response = await fetch(`${API_BASE}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                session_id: CURRENT_SESSION_ID,
                message: text,
                username: "Alya Naaz",
                github_username: "alyaanaazz"
            })
        });

        removeTypingIndicator();
        btnSend.disabled = false;

        if (response.ok) {
            const data = await response.json();
            appendMessage("assistant", data.reply);
            updateMetricsUI(data.xp, data.streak, data.current_topic);
        } else {
            appendMessage("assistant", "⚠️ Maaf, terjadi sedikit kendala koneksi backend. Pastikan server FastAPI sedang berjalan!");
        }
    } catch (err) {
        console.error("Chat error:", err);
        removeTypingIndicator();
        btnSend.disabled = false;
        appendMessage("assistant", "⚠️ Tidak dapat terhubung ke server backend TrackMate.");
    }
}

// Form submit event
chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    handleSendMessage();
});

// Quick pill click helper
function sendQuickMessage(text) {
    handleSendMessage(text);
}
