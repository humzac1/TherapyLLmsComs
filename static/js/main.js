// Global variables
let selectedFile = null;
let currentSessionId = null;
let system1Output = null;

// DOM elements
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileSize = document.getElementById('fileSize');
const removeFileBtn = document.getElementById('removeFile');
const processBtn = document.getElementById('processBtn');
const progressSection = document.getElementById('progressSection');
const resultsSection = document.getElementById('resultsSection');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');

// Initialize event listeners
function init() {
    // Drop zone events
    dropZone.addEventListener('click', () => fileInput.click());
    dropZone.addEventListener('dragover', handleDragOver);
    dropZone.addEventListener('dragleave', handleDragLeave);
    dropZone.addEventListener('drop', handleDrop);
    
    // File input events
    fileInput.addEventListener('change', handleFileSelect);
    
    // Remove file button
    removeFileBtn.addEventListener('click', removeFile);
    
    // Process button
    processBtn.addEventListener('click', processFile);
    
    // Tab switching
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => switchTab(btn.dataset.tab));
    });
}

// Drag and drop handlers
function handleDragOver(e) {
    e.preventDefault();
    dropZone.classList.add('drag-over');
}

function handleDragLeave(e) {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
}

function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
}

function handleFile(file) {
    // Check if file is PDF
    if (file.type !== 'application/pdf') {
        showError('Please select a PDF file');
        return;
    }
    
    // Check file size (50MB limit)
    if (file.size > 50 * 1024 * 1024) {
        showError('File size must be less than 50MB');
        return;
    }
    
    selectedFile = file;
    displayFileInfo(file);
}

function displayFileInfo(file) {
    fileName.textContent = file.name;
    fileSize.textContent = formatFileSize(file.size);
    
    dropZone.style.display = 'none';
    fileInfo.style.display = 'flex';
    processBtn.disabled = false;
}

function removeFile() {
    selectedFile = null;
    fileInput.value = '';
    
    dropZone.style.display = 'block';
    fileInfo.style.display = 'none';
    processBtn.disabled = true;
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Process file
async function processFile() {
    if (!selectedFile) return;
    
    // Disable button and show loader
    processBtn.disabled = true;
    processBtn.querySelector('.btn-text').style.display = 'none';
    processBtn.querySelector('.btn-loader').style.display = 'flex';
    
    // Show progress section
    progressSection.style.display = 'block';
    resultsSection.style.display = 'none';
    document.getElementById('chatSection').style.display = 'none';
    
    // Animate progress for System 1 only
    animateProgressSystem1();
    
    // Create form data
    const formData = new FormData();
    formData.append('file', selectedFile);
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to process file');
        }
        
        // Store session info
        currentSessionId = data.session_id;
        system1Output = data.system1_output;
        
        // Show chat interface after System 1 completes
        showChatInterface();
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
        resetUI();
    }
}

function animateProgressSystem1() {
    const progressFill = document.getElementById('progressFill');
    const steps = document.querySelectorAll('.step');
    
    // Step 1: System 1 Analysis
    setTimeout(() => {
        progressFill.style.width = '33%';
        steps[0].classList.add('active');
    }, 500);
}

function animateProgressSystem2() {
    const progressFill = document.getElementById('progressFill');
    const steps = document.querySelectorAll('.step');
    
    // Step 2: Patient Chat (already completed)
        progressFill.style.width = '66%';
        steps[1].classList.add('active');
    
    // Step 3: Final Summary
    setTimeout(() => {
        progressFill.style.width = '100%';
        steps[2].classList.add('active');
    }, 3000);
}

function showChatInterface() {
    setTimeout(() => {
        progressSection.style.display = 'none';
        
        // Show chat section
        const chatSection = document.getElementById('chatSection');
        chatSection.style.display = 'block';
        
        // Scroll to chat
        chatSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        
        // Reset button
        processBtn.disabled = false;
        processBtn.querySelector('.btn-text').style.display = 'block';
        processBtn.querySelector('.btn-loader').style.display = 'none';
        
        // Add initial greeting from the assistant
        addAssistantMessage("Hello! I've reviewed your therapy session transcript. I'd like to explore some of the themes we identified together. How are you feeling right now?");
    }, 2000);
}

async function sendMessage() {
    const chatInput = document.getElementById('chatInput');
    const message = chatInput.value.trim();
    
    if (!message || !currentSessionId) return;
    
    // Disable input while processing
    chatInput.disabled = true;
    document.getElementById('chatSendBtn').disabled = true;
    
    // Add user message to chat
    addUserMessage(message);
    
    // Clear input
    chatInput.value = '';
    
    try {
        const response = await fetch('/chat/send', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                message: message
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to send message');
        }
        
        // Add assistant response
        addAssistantMessage(data.response);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
    } finally {
        // Re-enable input
        chatInput.disabled = false;
        document.getElementById('chatSendBtn').disabled = false;
        chatInput.focus();
    }
}

function addUserMessage(message) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'chat-message user-message';
    messageDiv.innerHTML = `
        <div class="message-content">
            <div class="message-label">You</div>
            <div class="message-text">${escapeHtml(message)}</div>
        </div>
    `;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addAssistantMessage(message) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'chat-message assistant-message';
    messageDiv.innerHTML = `
        <div class="message-content">
            <div class="message-label">Therapist Assistant</div>
            <div class="message-text">${escapeHtml(message)}</div>
        </div>
    `;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

async function completeChat() {
    if (!currentSessionId) return;
    
    // Disable button and show progress
    document.getElementById('completeChatBtn').disabled = true;
    document.getElementById('chatSection').style.display = 'none';
    progressSection.style.display = 'block';
    
    // Animate progress for System 2
    animateProgressSystem2();
    
    try {
        const response = await fetch('/chat/complete', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to complete analysis');
        }
        
        // Display final results
        displayFinalResults(data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
        resetUI();
    }
}

function displayFinalResults(data) {
    setTimeout(() => {
        progressSection.style.display = 'none';
        
        // Display outputs (system2 is stored in hidden div for email use)
        document.getElementById('system1Output').textContent = system1Output;
        document.getElementById('chatHistoryOutput').textContent = data.chat_history;
        document.getElementById('system2Output').textContent = data.system2_output; // Hidden from user but available for email
        
        // Show results section
        resultsSection.style.display = 'block';
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 4000);
}

async function sendToTherapist() {
    const additionalNotes = document.getElementById('additionalNotes').value.trim();
    const emailBtn = document.querySelector('.email-btn');
    const emailStatus = document.getElementById('emailStatus');
    
    if (!currentSessionId) {
        showEmailStatus('error', 'Session not found. Please complete the analysis first.');
        return;
    }
    
    // Disable button
    emailBtn.disabled = true;
    emailBtn.innerHTML = `
        <svg class="spinner" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        Sending...
    `;
    
    try {
        const response = await fetch('/send-email', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                additional_notes: additionalNotes
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to send email');
        }
        
        showEmailStatus('success', '✓ Clinical summary sent successfully to therapist!');
        document.getElementById('additionalNotes').value = '';
        
    } catch (error) {
        console.error('Error:', error);
        showEmailStatus('error', '✗ Failed to send email: ' + error.message);
    } finally {
        // Re-enable button
        emailBtn.disabled = false;
        emailBtn.innerHTML = `
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
            Send Clinical Summary to Therapist
        `;
    }
}

function showEmailStatus(type, message) {
    const emailStatus = document.getElementById('emailStatus');
    emailStatus.className = `email-status ${type}`;
    emailStatus.textContent = message;
    emailStatus.style.display = 'block';
    
    // Auto hide after 5 seconds
    setTimeout(() => {
        emailStatus.style.display = 'none';
    }, 5000);
}

function switchTab(tabName) {
    // Update tab buttons
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.tab === tabName);
    });
    
    // Update panels
    const panels = document.querySelectorAll('.output-panel');
    panels.forEach(panel => {
        panel.classList.toggle('active', panel.id === `${tabName}Panel`);
    });
}

function downloadOutput(system) {
    window.location.href = `/download/${system}`;
}

function resetApp() {
    // Reset all sections
    removeFile();
    progressSection.style.display = 'none';
    resultsSection.style.display = 'none';
    document.getElementById('chatSection').style.display = 'none';
    
    // Reset progress
    document.getElementById('progressFill').style.width = '0%';
    document.querySelectorAll('.step').forEach(step => {
        step.classList.remove('active');
    });
    
    // Reset chat
    document.getElementById('chatMessages').innerHTML = '';
    document.getElementById('chatInput').value = '';
    document.getElementById('completeChatBtn').disabled = false;
    
    // Reset email section
    document.getElementById('additionalNotes').value = '';
    document.getElementById('emailStatus').style.display = 'none';
    
    // Reset tabs to show system1 by default
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.tab === 'system1');
    });
    const panels = document.querySelectorAll('.output-panel');
    panels.forEach(panel => {
        panel.classList.toggle('active', panel.id === 'system1Panel');
    });
    
    // Reset session
    currentSessionId = null;
    system1Output = null;
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Allow sending message with Enter key (Shift+Enter for new line)
document.addEventListener('DOMContentLoaded', () => {
    const chatInput = document.getElementById('chatInput');
    if (chatInput) {
        chatInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
    }
});

function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';
    
    // Auto hide after 5 seconds
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

function closeError() {
    errorMessage.style.display = 'none';
}

function resetUI() {
    processBtn.disabled = false;
    processBtn.querySelector('.btn-text').style.display = 'block';
    processBtn.querySelector('.btn-loader').style.display = 'none';
    progressSection.style.display = 'none';
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', init);

