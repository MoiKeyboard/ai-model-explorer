#!/usr/bin/env python3
from flask import Flask, render_template_string, request, jsonify
from subject_expert import subject_expert

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Subject Expert Chat</title>
    <style>
        body { font-family: Arial; margin: 20px; }
        #chat { border: 1px solid #ccc; height: 400px; overflow-y: scroll; padding: 10px; margin: 10px 0; }
        #input { width: 80%; padding: 8px; }
        button { padding: 8px 15px; }
        .message { margin: 5px 0; }
        .user { color: blue; }
        .expert { color: green; }
    </style>
</head>
<body>
    <h1>Computer Science Subject Expert</h1>
    <div id="chat">
        <div class="message"><strong>System:</strong> Subject Expert ready! Ask any computer science question.</div>
    </div>
    <div>
        <input type="text" id="input" placeholder="Ask a question..." onkeypress="handleEnter(event)">
        <button onclick="sendMessage()">Send</button>
    </div>

    <script>
        function addMessage(sender, message, className = '') {
            const chat = document.getElementById('chat');
            const div = document.createElement('div');
            div.className = `message ${className}`;
            div.innerHTML = `<strong>${sender}:</strong> ${message}`;
            chat.appendChild(div);
            chat.scrollTop = chat.scrollHeight;
        }

        function sendMessage() {
            const input = document.getElementById('input');
            const message = input.value.trim();
            if (!message) return;

            addMessage('You', message, 'user');
            input.value = '';

            fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message})
            })
            .then(r => r.json())
            .then(data => {
                addMessage('Expert', data.response, 'expert');
            });
        }

        function handleEnter(event) {
            if (event.key === 'Enter') sendMessage();
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    try:
        message = request.json['message']
        
        # Get response directly from agent
        response = subject_expert(message)
        
        return jsonify({"response": str(response)})
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9000, debug=False)