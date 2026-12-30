const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
const sendButton = document.getElementById("send-button");

// Store conversation history
let conversationHistory = [];

// Display messages
function displayMessage(role, content) {

    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", role);

    const contentDiv = document.createElement("div");
    contentDiv.classList.add("message-content");

    // Use textContent to safely display text
    contentDiv.textContent = content;

    messageDiv.appendChild(contentDiv);
    chatBox.appendChild(messageDiv);

    // Automatically scroll to latest message
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Handle form submission
chatForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const question = userInput.value.trim();

    if (!question) {
        return;
    }

    // Display user's question
    displayMessage("user", question);

    // Save user message
    conversationHistory.push({
        role: "user",
        content: question
    });

    userInput.value = "";

    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    try {

        // Send request to FastAPI
        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                messages: conversationHistory
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong");
        }

        // Get AI response
        const answer = data.answer;

        // Save assistant response
        conversationHistory.push({
            role: "assistant",
            content: answer
        });

        // Display AI response
        displayMessage("assistant", answer);

    }

    catch (error) {

        displayMessage(
            "assistant",
            "Error: " + error.message
        );

    }

    finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send";
        userInput.focus();

    }

});

// Send message using Enter
userInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();
        chatForm.requestSubmit();

    }

});