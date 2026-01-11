# Agentic Workflow System - Web UI

A beautiful drag-and-drop web interface for the dual multi-agent PDF analysis system.

## Features

- 🎯 **Drag & Drop Interface** - Simply drag your PDF into the browser
- 🤖 **Dual Agent Systems** - Automated processing through two sophisticated AI systems
- 📊 **Real-time Progress** - Visual feedback during analysis
- 📥 **Download Results** - Export both system outputs
- 🎨 **Modern UI** - Beautiful, responsive design with smooth animations

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root with your OpenAI API key:

```
OPENAI_API_KEY=your_api_key_here
```

### 3. Run the Web Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 4. Access the UI

Open your browser and navigate to:
```
http://localhost:5000
```

## How to Use

1. **Upload PDF**: 
   - Drag and drop your PDF file onto the upload zone, or
   - Click the upload zone to browse and select a file

2. **Process**:
   - Click the "Process PDF" button
   - Watch the progress indicators as both systems analyze your document

3. **View Results**:
   - Switch between System 1 and System 2 outputs using the tabs
   - System 1: Therapy Session Analysis
   - System 2: Implementation Strategy

4. **Download**:
   - Click the download button on either output panel to save the results
   - Files are also saved in the `outputs/` folder

5. **New Analysis**:
   - Click "Analyze Another PDF" to process a new document

## System Architecture

### System 1: Therapy Session Analysis
- Extracts and analyzes PDF content
- Coordinates 3 specialized sub-agents:
  1. Goals Agent - Identifies patient goals
  2. Challenges Agent - Maps obstacles and barriers
  3. Speech Patterns Agent - Analyzes communication style
- Outputs comprehensive therapy session analysis

### System 2: Implementation Strategy
- Takes System 1 output as input
- Coordinates 3 specialized sub-agents:
  1. Current Challenges Agent - Clinical assessment
  2. Goals & Realism Agent - Feasibility analysis
  3. Baseline State Agent - Tracking metrics
- Outputs actionable clinical summary

## File Structure

```
.
├── app.py                      # Flask web application
├── main.py                     # Original CLI script
├── master_agent.py             # System 1 orchestrator
├── master_agent_system2.py     # System 2 orchestrator
├── sub_agent.py                # Sub-agent implementation
├── config.py                   # System prompts & configuration
├── templates/
│   └── index.html              # Web UI template
├── static/
│   ├── css/
│   │   └── style.css           # UI styling
│   └── js/
│       └── main.js             # Frontend logic
├── uploads/                    # Temporary PDF uploads
└── outputs/                    # Generated output files
    ├── output.txt              # System 1 output
    └── output_system2.txt      # System 2 output
```

## Technical Details

### Backend (Flask)
- **Framework**: Flask 3.0.0
- **File Upload**: Werkzeug secure filename handling
- **Max File Size**: 50MB
- **Supported Format**: PDF only

### Frontend
- **Pure JavaScript** - No framework dependencies
- **Drag & Drop API** - Native HTML5 file handling
- **Responsive Design** - Works on desktop and mobile
- **Smooth Animations** - CSS transitions and keyframes

### AI Processing
- **Model**: GPT-4 Turbo Preview
- **Temperature**: 0.6 (balanced creativity/consistency)
- **Max Tokens**: 4096
- **Architecture**: Multi-agent orchestration with specialized sub-agents

## API Endpoints

### `GET /`
Returns the main web interface

### `POST /upload`
Uploads and processes a PDF file

**Request**: 
- Content-Type: `multipart/form-data`
- Body: `file` (PDF file)

**Response**:
```json
{
  "success": true,
  "system1_output": "...",
  "system2_output": "...",
  "message": "PDF processed successfully through both systems!"
}
```

### `GET /download/<system>`
Downloads the output file for the specified system

**Parameters**:
- `system`: `system1` or `system2`

**Response**: File download

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### File Upload Fails
- Check file size (must be < 50MB)
- Ensure file is a valid PDF
- Check server logs for detailed error messages

### OpenAI API Errors
- Verify your API key in `.env`
- Check API rate limits and usage
- Ensure sufficient API credits

### Processing Takes Too Long
- Large PDFs may take 2-5 minutes to process
- Check terminal for progress updates
- Ensure stable internet connection for API calls

## Development

To run in development mode with auto-reload:

```bash
export FLASK_ENV=development
python app.py
```

## Production Deployment

For production deployment, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## License

This project is part of the Agents Hackathon.

## Support

For issues or questions, please check the server logs in the terminal where `app.py` is running.

