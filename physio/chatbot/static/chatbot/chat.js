function sendMessage() {
    const input = document.getElementById("chat-input");
    const message = input.value.trim();
    if (!message) return;
    
    fetch("/chat/send/", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": getCSRFToken() },
        body: JSON.stringify({ message: message })
    }).then(response => response.json()).then(data => {
        if (data.success) {
            input.value = "";
            fetchMessages();
        }
    });
}

function fetchMessages() {
    fetch("/chat/")
        .then(response => response.text())
        .then(html => {
            const parser = new DOMParser();
            const doc = parser.parseFromString(html, 'text/html');
            document.getElementById("chat-box").innerHTML = doc.getElementById("chat-box").innerHTML;
        });
}

function getCSRFToken() {
    return document.cookie.split('; ').find(row => row.startsWith('csrftoken='))?.split('=')[1];
}

setInterval(fetchMessages, 3000); // Auto-refresh chat every 3 seconds
