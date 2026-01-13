document.addEventListener('DOMContentLoaded', function() {
    const goalInput = document.getElementById('goal-input');
    const generateBtn = document.getElementById('generate-btn');
    const chatMessages = document.getElementById('chat-messages');
    const hypothesesSection = document.getElementById('hypotheses-section');
    const hypothesesList = document.getElementById('hypotheses-list');
    const selectHypothesisBtn = document.getElementById('select-hypothesis-btn');
    const evolveHypothesisBtn = document.getElementById('evolve-hypothesis-btn');
    const progressSection = document.getElementById('progress-section');
    const progressFill = document.getElementById('progress-fill');
    const progressText = document.getElementById('progress-text');
    const developmentLog = document.getElementById('development-log');

    const API_BASE = window.location.origin;
    let selectedHypothesis = null;
    let hypotheses = [];

    generateBtn.addEventListener('click', generateHypotheses);
    goalInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            generateHypotheses();
        }
    });

    selectHypothesisBtn.addEventListener('click', developSelectedHypothesis);
    evolveHypothesisBtn.addEventListener('click', evolveHypothesis);

    function addMessage(content, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;

        const avatarDiv = document.createElement('div');
        avatarDiv.className = 'message-avatar';
        avatarDiv.innerHTML = isUser ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = `<p>${content}</p>`;

        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    async function generateHypotheses() {
        const goal = goalInput.value.trim();
        if (!goal) {
            alert('Please enter a goal or domain');
            return;
        }

        addMessage(goal, true);
        goalInput.value = '';
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating...';

        try {
            const response = await fetch(`${API_BASE}/api/hypotheses`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ goal })
            });

            const data = await response.json();

            if (response.ok) {
                hypotheses = data.hypotheses;
                addMessage(`Generated ${hypotheses.length} innovative hypotheses for "${goal}":`);
                displayHypotheses(hypotheses);
                hypothesesSection.style.display = 'block';
            } else {
                throw new Error(data.error || 'Failed to generate hypotheses');
            }
        } catch (error) {
            console.error('Generate hypotheses error:', error);
            addMessage(`Error: ${error.message}`, false);
        } finally {
            generateBtn.disabled = false;
            generateBtn.innerHTML = '<i class="fas fa-magic"></i> Generate';
        }
    }

    function displayHypotheses(hyps) {
        hypothesesList.innerHTML = '';
        hyps.forEach((hyp, index) => {
            const hypDiv = document.createElement('div');
            hypDiv.className = 'hypothesis-item';
            hypDiv.innerHTML = `
                <input type="radio" name="hypothesis" value="${index}" id="hyp-${index}">
                <label for="hyp-${index}">${hyp}</label>
            `;
            hypDiv.addEventListener('click', () => selectHypothesis(index));
            hypothesesList.appendChild(hypDiv);
        });
    }

    function selectHypothesis(index) {
        selectedHypothesis = hypotheses[index];
        document.querySelectorAll('.hypothesis-item').forEach((item, i) => {
            item.classList.toggle('selected', i === index);
        });
        document.querySelector(`#hyp-${index}`).checked = true;
        selectHypothesisBtn.disabled = false;
        evolveHypothesisBtn.disabled = false;
    }

    async function developSelectedHypothesis() {
        if (!selectedHypothesis) return;

        progressSection.style.display = 'block';
        selectHypothesisBtn.disabled = true;
        evolveHypothesisBtn.disabled = true;
        progressFill.style.width = '0%';
        progressText.textContent = 'Initializing development...';
        developmentLog.innerHTML = '';

        addMessage(`Developing hypothesis: "${selectedHypothesis}"`, true);

        try {
            // Simulate progress
            const steps = [
                'Analyzing hypothesis...',
                'Planning development steps...',
                'Executing tasks...',
                'Reviewing results...',
                'Optimizing...',
                'Finalizing...'
            ];

            for (let i = 0; i < steps.length; i++) {
                await new Promise(resolve => setTimeout(resolve, 1000));
                progressFill.style.width = `${((i + 1) / steps.length) * 100}%`;
                progressText.textContent = steps[i];
                addLogEntry(steps[i]);
            }

            const response = await fetch(`${API_BASE}/api/develop`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ hypothesis: selectedHypothesis })
            });

            const data = await response.json();

            if (response.ok) {
                progressText.textContent = 'Development completed successfully!';
                addMessage('Hypothesis development completed! Check the logs for details.', false);
            } else {
                throw new Error(data.error || 'Development failed');
            }
        } catch (error) {
            console.error('Develop hypothesis error:', error);
            progressText.textContent = 'Development failed';
            addMessage(`Error: ${error.message}`, false);
        }
    }

    async function evolveHypothesis() {
        if (!selectedHypothesis) return;

        addMessage(`Evolving hypothesis: "${selectedHypothesis}"`, true);

        // For now, just regenerate with feedback
        const feedback = prompt('Enter feedback for evolution:');
        if (feedback) {
            try {
                // This would need a backend endpoint for evolution
                addMessage('Evolution feature coming soon! For now, try generating new hypotheses.', false);
            } catch (error) {
                addMessage(`Evolution error: ${error.message}`, false);
            }
        }
    }

    function addLogEntry(message) {
        const logEntry = document.createElement('div');
        logEntry.className = 'log-entry';
        logEntry.textContent = `[${new Date().toLocaleTimeString()}] ${message}`;
        developmentLog.appendChild(logEntry);
        developmentLog.scrollTop = developmentLog.scrollHeight;
    }
});

    function displayTasks(tasks) {
        if (tasks.length === 0) {
            tasksList.innerHTML = '<p>No tasks found. Add your first task above!</p>';
            return;
        }

        tasksList.innerHTML = tasks.map((task, index) => `
            <div class="task-item ${task.completed ? 'completed' : ''}" style="animation-delay: ${index * 0.1}s">
                <div>
                    <div class="task-title">${escapeHtml(task.title)}</div>
                    <div class="task-status">ID: ${task.id} | Status: ${task.completed ? 'Completed' : 'Pending'}</div>
                </div>
            </div>
        `).join('');
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
});