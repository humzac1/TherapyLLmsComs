// Global variables
let selectedFile = null;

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
    
    // Animate progress
    animateProgress();
    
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
        
        // Display results
        displayResults(data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
        resetUI();
    }
}

function animateProgress() {
    const progressFill = document.getElementById('progressFill');
    const steps = document.querySelectorAll('.step');
    
    // Step 1: System 1 Analysis (0-50%)
    setTimeout(() => {
        progressFill.style.width = '33%';
        steps[0].classList.add('active');
    }, 500);
    
    // Step 2: System 2 Strategy (50-90%)
    setTimeout(() => {
        progressFill.style.width = '66%';
        steps[1].classList.add('active');
    }, 3000);
    
    // Step 3: Complete (90-100%)
    setTimeout(() => {
        progressFill.style.width = '100%';
        steps[2].classList.add('active');
    }, 6000);
}

function displayResults(data) {
    // Hide progress section
    setTimeout(() => {
        progressSection.style.display = 'none';
        
        // Display outputs
        document.getElementById('system1Output').textContent = data.system1_output;
        document.getElementById('system2Output').textContent = data.system2_output;
        
        // Show results section
        resultsSection.style.display = 'block';
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        
        // Reset button
        processBtn.disabled = false;
        processBtn.querySelector('.btn-text').style.display = 'block';
        processBtn.querySelector('.btn-loader').style.display = 'none';
    }, 7000);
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
    
    // Reset progress
    document.getElementById('progressFill').style.width = '0%';
    document.querySelectorAll('.step').forEach(step => {
        step.classList.remove('active');
    });
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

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

