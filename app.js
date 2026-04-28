function sendMessage() {
    const userInput = document.getElementById("user-input").value;
    if (!userInput.trim()) return;

    // Add user message
    const chatBox = document.getElementById("chat-box");
    chatBox.innerHTML += `\nYou: ${userInput}\n`;

    // Send to server
    fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ prompt: userInput }),
    })
    .then(response => response.json())
    .then(data => {
        chatBox.innerHTML += `\nBot: ${data.response}\n`;
        chatBox.scrollTop = chatBox.scrollHeight; // auto scroll to bottom
    })
    .catch(error => {
        chatBox.innerHTML += `\nError: ${error}\n`;
    });

    document.getElementById("user-input").value = '';
}
