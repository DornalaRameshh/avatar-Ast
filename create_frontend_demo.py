"""
Frontend Integration Example
HTML/JavaScript demo for Avatar AI integration
"""

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Avatar AI Assistant - iTimeGov</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 90%;
            max-width: 1200px;
            height: 90vh;
            display: grid;
            grid-template-columns: 1fr 2fr;
            overflow: hidden;
        }
        
        .avatar-section {
            background: linear-gradient(180deg, #4a5568 0%, #2d3748 100%);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 2rem;
        }
        
        .avatar-placeholder {
            width: 300px;
            height: 300px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 4rem;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        .status {
            color: white;
            font-size: 1.2rem;
            margin-bottom: 1rem;
        }
        
        .status-indicator {
            width: 12px;
            height: 12px;
            background: #48bb78;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        .chat-section {
            display: flex;
            flex-direction: column;
            padding: 2rem;
        }
        
        .chat-header {
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 1rem;
            margin-bottom: 1rem;
        }
        
        h1 {
            color: #2d3748;
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }
        
        .subtitle {
            color: #718096;
            font-size: 1rem;
        }
        
        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 1rem;
            background: #f7fafc;
            border-radius: 10px;
            margin-bottom: 1rem;
        }
        
        .message {
            margin-bottom: 1rem;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .message-user {
            text-align: right;
        }
        
        .message-content {
            display: inline-block;
            padding: 1rem;
            border-radius: 10px;
            max-width: 70%;
        }
        
        .message-user .message-content {
            background: #667eea;
            color: white;
        }
        
        .message-assistant .message-content {
            background: white;
            color: #2d3748;
            border: 2px solid #e2e8f0;
        }
        
        .message-info {
            font-size: 0.8rem;
            color: #718096;
            margin-top: 0.5rem;
        }
        
        .input-section {
            display: flex;
            gap: 1rem;
        }
        
        input {
            flex: 1;
            padding: 1rem;
            border: 2px solid #e2e8f0;
            border-radius: 10px;
            font-size: 1rem;
            outline: none;
            transition: border-color 0.3s;
        }
        
        input:focus {
            border-color: #667eea;
        }
        
        button {
            padding: 1rem 2rem;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 1rem;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        button:hover {
            background: #5a67d8;
        }
        
        button:disabled {
            background: #cbd5e0;
            cursor: not-allowed;
        }
        
        .loading {
            text-align: center;
            color: #718096;
            padding: 1rem;
        }
        
        .loading::after {
            content: '...';
            animation: dots 1.5s infinite;
        }
        
        @keyframes dots {
            0%, 20% { content: '.'; }
            40% { content: '..'; }
            60%, 100% { content: '...'; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="avatar-section">
            <div class="avatar-placeholder">
                🤖
            </div>
            <div class="status">
                <span class="status-indicator"></span>
                <span id="status-text">Ready</span>
            </div>
        </div>
        
        <div class="chat-section">
            <div class="chat-header">
                <h1>Avatar AI Assistant</h1>
                <p class="subtitle">Your iTimeGov Virtual Helper</p>
            </div>
            
            <div class="chat-messages" id="chat-messages">
                <div class="message message-assistant">
                    <div class="message-content">
                        Hello! I'm your iTimeGov assistant. I can help you with:
                        <ul style="margin-top: 0.5rem; padding-left: 1.5rem;">
                            <li>Timesheet submission</li>
                            <li>Project management</li>
                            <li>Approval workflows</li>
                            <li>Earned Value Management (EVM)</li>
                            <li>User roles and permissions</li>
                        </ul>
                        What would you like to know?
                    </div>
                </div>
            </div>
            
            <div class="input-section">
                <input 
                    type="text" 
                    id="question-input" 
                    placeholder="Ask me anything about iTimeGov..."
                    onkeypress="handleKeyPress(event)"
                />
                <button onclick="sendQuestion()" id="send-button">Send</button>
            </div>
        </div>
    </div>
    
    <script>
        const API_BASE_URL = 'http://localhost:8000';
        let sessionId = null;
        let isProcessing = false;
        
        // Initialize session on load
        async function initSession() {
            try {
                updateStatus('Initializing...');
                
                const response = await fetch(`${API_BASE_URL}/sessions`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        user_id: 'demo_user_' + Date.now()
                    })
                });
                
                if (response.ok) {
                    const data = await response.json();
                    sessionId = data.session_id;
                    updateStatus('Ready');
                    console.log('Session created:', sessionId);
                } else {
                    updateStatus('Error');
                    console.error('Failed to create session');
                }
            } catch (error) {
                updateStatus('Offline');
                console.error('Initialization error:', error);
                // Continue in offline mode
            }
        }
        
        function updateStatus(status) {
            document.getElementById('status-text').textContent = status;
        }
        
        function addMessage(content, isUser, metadata = {}) {
            const messagesDiv = document.getElementById('chat-messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'message-user' : 'message-assistant'}`;
            
            let html = `<div class="message-content">${content}</div>`;
            
            if (metadata.confidence !== undefined) {
                html += `<div class="message-info">Confidence: ${(metadata.confidence * 100).toFixed(1)}%`;
                if (metadata.agent_path) {
                    html += ` | Path: ${metadata.agent_path.join(' → ')}`;
                }
                html += `</div>`;
            }
            
            messageDiv.innerHTML = html;
            messagesDiv.appendChild(messageDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        function showLoading() {
            const messagesDiv = document.getElementById('chat-messages');
            const loadingDiv = document.createElement('div');
            loadingDiv.className = 'loading';
            loadingDiv.id = 'loading-indicator';
            loadingDiv.textContent = 'Thinking';
            messagesDiv.appendChild(loadingDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        function hideLoading() {
            const loadingDiv = document.getElementById('loading-indicator');
            if (loadingDiv) {
                loadingDiv.remove();
            }
        }
        
        async function sendQuestion() {
            if (isProcessing) return;
            
            const input = document.getElementById('question-input');
            const question = input.value.trim();
            
            if (!question) return;
            
            // Add user message
            addMessage(question, true);
            input.value = '';
            
            // Show loading
            isProcessing = true;
            document.getElementById('send-button').disabled = true;
            updateStatus('Thinking...');
            showLoading();
            
            try {
                const response = await fetch(`${API_BASE_URL}/ask`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        session_id: sessionId || 'demo_session',
                        question: question,
                        include_audio: false
                    })
                });
                
                hideLoading();
                
                if (response.ok) {
                    const data = await response.json();
                    addMessage(data.answer, false, {
                        confidence: data.confidence,
                        agent_path: data.agent_path
                    });
                } else {
                    addMessage('Sorry, I encountered an error. Please try again.', false);
                }
            } catch (error) {
                hideLoading();
                addMessage('Sorry, I\'m having trouble connecting. Please check the API server.', false);
                console.error('Error:', error);
            } finally {
                isProcessing = false;
                document.getElementById('send-button').disabled = false;
                updateStatus('Ready');
            }
        }
        
        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendQuestion();
            }
        }
        
        // Initialize on page load
        window.addEventListener('load', initSession);
        
        // Cleanup on page unload
        window.addEventListener('beforeunload', async () => {
            if (sessionId) {
                await fetch(`${API_BASE_URL}/sessions/${sessionId}`, {
                    method: 'DELETE'
                });
            }
        });
    </script>
</body>
</html>
"""

# Save to file
with open("frontend_demo.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Frontend demo created: frontend_demo.html")
print("Open this file in a browser after starting the API server.")
