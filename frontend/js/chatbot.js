// ============================================================
// BACKEND
// ============================================================

const CHATBOT_API_URL =
    "https://mindbalance-ai-3.onrender.com/api/chat";


// ============================================================
// ELEMENTS
// ============================================================

const chatbot =
    document.getElementById(
        "chatbot"
    );

const minimizeChat =
    document.getElementById(
        "minimizeChat"
    );

const openChat =
    document.getElementById(
        "openChat"
    );

const chatForm =
    document.getElementById(
        "chatForm"
    );

const chatInput =
    document.getElementById(
        "chatInput"
    );

const chatMessages =
    document.getElementById(
        "chatMessages"
    );


// ============================================================
// MINIMIZE
// ============================================================

if (minimizeChat) {

    minimizeChat.addEventListener(
        "click",
        function () {

            chatbot.classList.add(
                "chatbot-hidden"
            );

            openChat.classList.add(
                "chat-open-visible"
            );

        }
    );
}


// ============================================================
// OPEN
// ============================================================

if (openChat) {

    openChat.addEventListener(
        "click",
        function () {

            chatbot.classList.remove(
                "chatbot-hidden"
            );

            openChat.classList.remove(
                "chat-open-visible"
            );

            chatInput.focus();

        }
    );
}


// ============================================================
// ADD MESSAGE
// ============================================================

function addMessage(
    text,
    sender,
    label = ""
) {

    const message =
        document.createElement(
            "div"
        );


    message.className =
        sender === "user"
            ? "user-message"
            : "bot-message";


    if (sender === "bot") {

        message.innerHTML = `

            <span class="message-label">
                ${escapeHtml(label || "general question")}
            </span>

            <p>
                ${escapeHtml(text)}
            </p>

        `;

    } else {

        message.innerHTML = `

            <p>
                ${escapeHtml(text)}
            </p>

        `;

    }


    chatMessages.appendChild(
        message
    );


    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


// ============================================================
// TYPING
// ============================================================

function showTyping() {

    const typing =
        document.createElement(
            "div"
        );

    typing.id =
        "typingMessage";

    typing.className =
        "bot-message typing";

    typing.innerHTML = `
        <span class="message-label">
            MindBot
        </span>
        <p>
            Thinking...
        </p>
    `;

    chatMessages.appendChild(
        typing
    );

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


function removeTyping() {

    const typing =
        document.getElementById(
            "typingMessage"
        );

    if (typing) {
        typing.remove();
    }
}


// ============================================================
// CHAT
// ============================================================

if (chatForm) {

    chatForm.addEventListener(
        "submit",
        async function (event) {

            event.preventDefault();


            const question =
                chatInput.value.trim();


            if (!question) {
                return;
            }


            addMessage(
                question,
                "user"
            );


            chatInput.value = "";

            chatInput.disabled = true;


            showTyping();


            try {

                const response =
                    await fetch(
                        CHATBOT_API_URL,
                        {
                            method: "POST",

                            headers: {
                                "Content-Type":
                                    "application/json"
                            },

                            body:
                                JSON.stringify({
                                    question:
                                        question
                                })
                        }
                    );


                if (!response.ok) {

                    throw new Error(
                        "Chat request failed."
                    );

                }


                const data =
                    await response.json();


                removeTyping();


                if (data.answer) {

                    addMessage(
                        data.answer,
                        "bot",
                        data.label ||
                            "general question"
                    );

                } else {

                    addMessage(
                        "I could not generate an answer right now.",
                        "bot",
                        "general question"
                    );

                }

            } catch (error) {

                console.error(
                    "Chatbot error:",
                    error
                );


                removeTyping();


                addMessage(
                    "I cannot reach the chatbot server right now. Please make sure the FastAPI backend is running on port 8000.",
                    "bot",
                    "general question"
                );

            } finally {

                chatInput.disabled =
                    false;

                chatInput.focus();

            }

        }
    );
}


// ============================================================
// ESCAPE HTML
// ============================================================

function escapeHtml(value) {

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}