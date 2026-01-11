"""
Flask Web Application for Agentic Workflow System
Provides a drag-and-drop UI for PDF processing
"""

import os
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from master_agent import MasterAgent
from master_agent_system2 import MasterAgentSystem2
import traceback

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('outputs', exist_ok=True)

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Render the main page with drag-and-drop interface."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle PDF file upload and process through both agent systems."""
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        # Check if file was selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check if file is allowed
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save the uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process through System 1
        print(f"\n{'='*60}")
        print(f"Starting System 1 processing for: {filename}")
        print(f"{'='*60}")
        
        master1 = MasterAgent()
        system1_output = master1.orchestrate(filepath)
        
        # Save System 1 output
        system1_output_path = os.path.join('outputs', 'output.txt')
        with open(system1_output_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 1: THERAPY SESSION ANALYSIS\n")
            f.write("="*60 + "\n\n")
            f.write(system1_output)
        
        print(f"\n✓ System 1 completed and saved to: {system1_output_path}")
        
        # Process through System 2
        print(f"\n{'='*60}")
        print(f"Starting System 2 processing...")
        print(f"{'='*60}")
        
        master2 = MasterAgentSystem2()
        system2_output = master2.orchestrate(system1_output_path)
        
        # Save System 2 output
        system2_output_path = os.path.join('outputs', 'output_system2.txt')
        with open(system2_output_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 2: IMPLEMENTATION STRATEGY\n")
            f.write("="*60 + "\n\n")
            f.write(system2_output)
        
        print(f"\n✓ System 2 completed and saved to: {system2_output_path}")
        
        # Clean up uploaded file (optional)
        # os.remove(filepath)
        
        return jsonify({
            'success': True,
            'system1_output': system1_output,
            'system2_output': system2_output,
            'message': 'PDF processed successfully through both systems!'
        })
    
    except Exception as e:
        print(f"\n❌ Error during processing: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500

@app.route('/download/<system>')
def download_output(system):
    """Download the output file for a specific system."""
    try:
        if system == 'system1':
            filepath = os.path.join('outputs', 'output.txt')
        elif system == 'system2':
            filepath = os.path.join('outputs', 'output_system2.txt')
        else:
            return jsonify({'error': 'Invalid system specified'}), 400
        
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            return jsonify({'error': 'Output file not found'}), 404
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Starting Agentic Workflow Web UI")
    print("="*60)
    print("Access the application at: http://localhost:5000")
    print("="*60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)

