
const API_URL = "http://127.0.0.1:8000/chat";

const messageInput = document.getElementById("message-input");
const sendBtn = document.getElementById("send-btn");
const chatMessages = document.getElementById("chat-messages");
const newChatBtn = document.getElementById("new-chat-btn");
const conversationList = document.getElementById("conversation-list");

let conversationId = null;

function addMessage(sender, message) {

    const messageDiv = document.createElement("div");

    messageDiv.style.padding = "15px";
    messageDiv.style.marginBottom = "15px";
    messageDiv.style.borderRadius = "10px";
    messageDiv.style.maxWidth = "80%";
    messageDiv.style.whiteSpace = "pre-wrap";
    messageDiv.style.overflowWrap = "anywhere";

    if (sender === "You") {
        messageDiv.style.background = "#dcf8c6";
        messageDiv.style.marginLeft = "auto";
    } else {
        messageDiv.style.background = "#f1f1f1";
    }

    const senderName = document.createElement("strong");
    senderName.textContent = sender;

    const messageText = document.createElement("p");
    messageText.textContent = message;
    messageText.style.marginTop = "8px";

    messageDiv.appendChild(senderName);
    messageDiv.appendChild(messageText);

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageDiv;
}


async function sendMessage() {

    const message = messageInput.value.trim();

    if (!message) return;

    addMessage("You", message);

    messageInput.value = "";
    sendBtn.disabled = true;

    const loadingMessage = addMessage("AI", "");

    const messageText = loadingMessage.querySelector("p");

    try {

        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                conversation_id: conversationId
            })
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        if (!response.body) {
            throw new Error("Streaming is not supported by this response.");
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        let buffer = "";

        while (true) {

            const { value, done } = await reader.read();

            if (done) break;

            buffer += decoder.decode(value, { stream: true });

            const lines = buffer.split("\n");

            buffer = lines.pop();

            for (const line of lines) {

                if (!line.trim()) continue;

                const data = JSON.parse(line);

                if (data.type === "chunk") {

                    messageText.textContent += data.content;

                    chatMessages.scrollTop =
                        chatMessages.scrollHeight;

                } else if (data.type === "done") {

                    conversationId = data.conversation_id;

                } else if (data.type === "error") {

                    throw new Error(data.message);

                }
            }
        }

        if (buffer.trim()) {
            const data = JSON.parse(buffer);

            if (data.type === "chunk") {
                messageText.textContent += data.content;
            } else if (data.type === "done") {
                conversationId = data.conversation_id;
            } else if (data.type === "error") {
                throw new Error(data.message);
            }
        }

        if (conversationList.children.length === 0) {

            const historyItem = document.createElement("p");

            historyItem.textContent = "Current conversation";
            historyItem.style.marginTop = "10px";

            conversationList.appendChild(historyItem);
        }

    } catch (error) {

        messageText.textContent =
            "Unable to connect to the chatbot. " + error.message;

        console.error(error);

    } finally {

        sendBtn.disabled = false;
        messageInput.focus();

    }
}


// Send button
sendBtn.addEventListener("click", sendMessage);


// Enter key
messageInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();
        sendMessage();

    }

});


// New conversation
newChatBtn.addEventListener("click", function() {

    conversationId = null;

    chatMessages.innerHTML = `
        <div class="welcome-message">
            <h2>Hello! 👋</h2>
            <p>How can I help you today?</p>
        </div>
    `;

});
