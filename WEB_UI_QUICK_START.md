# 🚀 Web UI Quick Start Guide

Get the Agentic Workflow System web interface up and running in 3 minutes!

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Internet connection

## Installation Steps

### Step 1: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
echo "OPENAI_API_KEY=your_actual_api_key_here" > .env
```

**Important**: Replace `your_actual_api_key_here` with your real OpenAI API key.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Web Application

**Option A - Using the startup script (recommended):**

On macOS/Linux:
```bash
./start_web_ui.sh
```

On Windows:
```bash
start_web_ui.bat
```

**Option B - Direct Python command:**

```bash
python app.py
```

### Step 4: Access the Web Interface

Open your browser and go to:
```
http://localhost:5000
```

## Using the Web Interface

### 1. Upload Your PDF

![Drag and Drop](https://via.placeholder.com/800x400/1e293b/6366f1?text=Drag+%26+Drop+Your+PDF+Here)

**Two ways to upload:**
- 🖱️ **Drag & Drop**: Drag your PDF file directly onto the upload zone
- 📁 **Browse**: Click the upload zone to open a file browser

**Requirements:**
- File format: PDF only
- Maximum size: 50MB
- Content: Therapy session transcripts (as designed)

### 2. Process the PDF

After uploading, click the **"Process PDF"** button.

You'll see a progress indicator showing three stages:
1. ⚙️ **System 1: Analysis** - Extracting goals, challenges, and speech patterns
2. 🎯 **System 2: Strategy** - Creating implementation plans and clinical summaries
3. ✅ **Complete** - Results ready!

**Processing Time:**
- Small PDFs (1-5 pages): 30-60 seconds
- Medium PDFs (5-20 pages): 1-3 minutes
- Large PDFs (20+ pages): 3-5 minutes

### 3. View Results

Once processing is complete, you'll see two tabs:

**📊 System 1: Therapy Session Analysis**
- Executive summary
- Patient goals (grouped & prioritized)
- Core challenges
- Speech pattern insights
- Integrated treatment plan
- Progress tracking framework

**🎯 System 2: Implementation Strategy**
- Clinical summary for therapist
- Current challenges assessment
- Goals & feasibility analysis
- Baseline clinical snapshot
- Treatment focus for next sessions

**Switch between tabs** to view different outputs.

### 4. Download Results

Click the **"Download"** button in either tab to save the output as a text file.

**Files are also automatically saved to:**
- `outputs/output.txt` - System 1 output
- `outputs/output_system2.txt` - System 2 output

### 5. Process Another PDF

Click **"Analyze Another PDF"** to process a new document.

## Tips & Tricks

### 💡 Best Practices

1. **PDF Quality**: Ensure your PDF has clear, readable text (not scanned images)
2. **File Size**: Compress large PDFs to speed up processing
3. **Keep Window Open**: Don't close the browser while processing
4. **Check Console**: If issues occur, check the terminal for detailed logs

### 🔍 Troubleshooting

**"No file uploaded" error:**
- Make sure you clicked "Process PDF" after selecting a file
- Try refreshing the page and uploading again

**"Only PDF files are allowed" error:**
- Verify your file has a `.pdf` extension
- Try converting other formats to PDF first

**Processing takes too long:**
- Large files can take 3-5 minutes
- Check the terminal for progress updates
- Ensure stable internet connection (for OpenAI API)

**"Error processing file" message:**
- Check that your OpenAI API key is correctly set in `.env`
- Verify you have API credits available
- Check terminal logs for detailed error messages

### 🛠️ Advanced Usage

**Change Port:**
Edit `app.py`, line 124:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

**Increase File Size Limit:**
Edit `app.py`, line 12:
```python
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB instead of 50MB
```

**Access from Other Devices:**
If running on your local network, access from other devices using:
```
http://YOUR_COMPUTER_IP:5000
```

Find your IP:
- macOS/Linux: `ifconfig | grep inet`
- Windows: `ipconfig`

## System Architecture Overview

```
┌─────────────┐
│  PDF File   │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────┐
│   Flask Web Server          │
│   (app.py)                  │
└──────┬──────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│   System 1: Master Agent    │
│   ├─ Goals Agent            │
│   ├─ Challenges Agent       │
│   └─ Speech Patterns Agent  │
└──────┬──────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│   output.txt                │
└──────┬──────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│   System 2: Master Agent    │
│   ├─ Current Challenges     │
│   ├─ Goals & Realism        │
│   └─ Baseline State         │
└──────┬──────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│   output_system2.txt        │
└─────────────────────────────┘
```

## Key Features

✨ **Drag & Drop Interface** - Intuitive file upload  
🎨 **Beautiful Modern UI** - Dark theme with smooth animations  
📊 **Real-time Progress** - Visual feedback during processing  
🔄 **Dual Systems** - Two specialized agent orchestrations  
💾 **Auto-save** - Results saved automatically  
📥 **Easy Download** - One-click export  
📱 **Responsive** - Works on desktop and mobile  

## Need Help?

1. **Check the terminal** where `app.py` is running for detailed logs
2. **Read the full README** at `README_WEB_UI.md`
3. **Review configuration** in `config.py` for system prompts
4. **Test with a small PDF** first to verify everything works

## What's Next?

- Try processing different PDF documents
- Review and customize agent prompts in `config.py`
- Adjust system behavior for your specific use case
- Deploy to a production server with Gunicorn

---

**Enjoy using the Agentic Workflow System! 🎉**

