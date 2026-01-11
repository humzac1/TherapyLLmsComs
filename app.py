"""
Flask Web Application for Agentic Workflow System
Provides a drag-and-drop UI for PDF processing
"""

import os
from flask import Flask, render_template, request, jsonify, send_file, session
from werkzeug.utils import secure_filename
from master_agent import MasterAgent
from master_agent_system2 import MasterAgentSystem2
from chat_agent import ChatAgent
import traceback
import uuid
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here-change-in-production')

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('outputs', exist_ok=True)

# In-memory storage for chat sessions and system outputs
chat_sessions = {}
system_outputs = {}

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
    """Handle PDF file upload and process through System 1 only."""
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
        # Extract PDF content first for later use
        pdf_content = master1.extract_pdf_content(filepath)
        system1_output = master1.orchestrate(filepath)
        
        # Save System 1 output
        system1_output_path = os.path.join('outputs', 'output.txt')
        with open(system1_output_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 1: THERAPY SESSION ANALYSIS\n")
            f.write("="*60 + "\n\n")
            f.write(system1_output)
        
        print(f"\n✓ System 1 completed and saved to: {system1_output_path}")
        
        # Create a session ID for this workflow
        session_id = str(uuid.uuid4())
        
        # Store System 1 output and PDF content for later use
        system_outputs[session_id] = {
            'system1_output': system1_output,
            'system1_output_path': system1_output_path,
            'pdf_content': pdf_content
        }
        
        # Initialize chat agent with System 1 output AND original PDF content
        chat_agent = ChatAgent(system1_output, pdf_content)
        chat_sessions[session_id] = chat_agent
        
        print(f"\n✓ Chat session initialized with ID: {session_id}")
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'system1_output': system1_output,
            'message': 'PDF processed successfully! You can now chat with the therapeutic assistant.'
        })
    
    except Exception as e:
        print(f"\n❌ Error during processing: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500

@app.route('/chat/send', methods=['POST'])
def send_chat_message():
    """Handle chat messages from the patient."""
    try:
        data = request.json
        session_id = data.get('session_id')
        message = data.get('message')
        
        if not session_id or not message:
            return jsonify({'error': 'Missing session_id or message'}), 400
        
        if session_id not in chat_sessions:
            return jsonify({'error': 'Invalid session ID'}), 404
        
        # Get the chat agent for this session
        chat_agent = chat_sessions[session_id]
        
        # Process the message
        response = chat_agent.send_message(message)
        
        return jsonify({
            'success': True,
            'response': response
        })
    
    except Exception as e:
        print(f"\n❌ Error in chat: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Error processing message: {str(e)}'}), 500


@app.route('/chat/complete', methods=['POST'])
def complete_chat():
    """Complete the chat session and process through System 2."""
    try:
        data = request.json
        session_id = data.get('session_id')
        
        if not session_id:
            return jsonify({'error': 'Missing session_id'}), 400
        
        if session_id not in chat_sessions:
            return jsonify({'error': 'Invalid session ID'}), 404
        
        # Get chat history and System 1 output
        chat_agent = chat_sessions[session_id]
        chat_history = chat_agent.get_formatted_history()
        system1_output = system_outputs[session_id]['system1_output']
        
        print(f"\n{'='*60}")
        print(f"Starting System 2 processing with chat history...")
        print(f"{'='*60}")
        
        # Create a combined input for System 2
        combined_input_path = os.path.join('outputs', f'combined_input_{session_id}.txt')
        with open(combined_input_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 1: INITIAL THERAPY SESSION ANALYSIS\n")
            f.write("="*60 + "\n\n")
            f.write(system1_output)
            f.write("\n\n" + "="*60 + "\n")
            f.write("FOLLOW-UP CONVERSATION WITH PATIENT\n")
            f.write("="*60 + "\n\n")
            f.write(chat_history)
        
        # Process through System 2
        master2 = MasterAgentSystem2()
        system2_output = master2.orchestrate(combined_input_path)
        
        # Save System 2 output
        system2_output_path = os.path.join('outputs', 'output_system2.txt')
        with open(system2_output_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 2: CLINICAL SUMMARY\n")
            f.write("="*60 + "\n\n")
            f.write(system2_output)
        
        print(f"\n✓ System 2 completed and saved to: {system2_output_path}")
        
        # Store the outputs
        system_outputs[session_id]['chat_history'] = chat_history
        system_outputs[session_id]['system2_output'] = system2_output
        
        # Clean up session (optional)
        # del chat_sessions[session_id]
        
        return jsonify({
            'success': True,
            'system2_output': system2_output,
            'chat_history': chat_history,
            'message': 'Analysis complete!'
        })
    
    except Exception as e:
        print(f"\n❌ Error completing chat: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Error completing analysis: {str(e)}'}), 500


@app.route('/send-email', methods=['POST'])
def send_email():
    """Send clinical summary to therapist via email."""
    try:
        data = request.json
        session_id = data.get('session_id')
        additional_notes = data.get('additional_notes', '')
        
        if not session_id:
            return jsonify({'error': 'Missing session_id'}), 400
        
        if session_id not in system_outputs:
            return jsonify({'error': 'Invalid session ID'}), 404
        
        # Get all the data
        system1_output = system_outputs[session_id].get('system1_output', '')
        chat_history = system_outputs[session_id].get('chat_history', '')
        system2_output = system_outputs[session_id].get('system2_output', '')
        
        # Create email content
        therapist_email = "humzac1@gmail.com"
        
        # Create HTML email
        email_body = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; }}
                .section {{ margin: 20px 0; padding: 20px; background: #f8f9fa; border-radius: 8px; }}
                .section-title {{ font-size: 1.2em; font-weight: bold; color: #667eea; margin-bottom: 10px; }}
                .notes {{ background: #fff3cd; border-left: 4px solid #ffc107; padding: 15px; margin: 20px 0; }}
                .summary {{ background: #d1f2eb; border-left: 4px solid #10b981; padding: 15px; }}
                .footer {{ margin-top: 30px; padding-top: 20px; border-top: 2px solid #e0e0e0; color: #666; font-size: 0.9em; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📋 Clinical Summary Report</h1>
                    <p>Appointment Follow Up System</p>
                    <p><strong>Generated:</strong> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
                </div>
                
                {f'''
                <div class="notes">
                    <div class="section-title">📝 Additional Notes from Patient/Staff</div>
                    <p>{additional_notes}</p>
                </div>
                ''' if additional_notes else ''}
                
                <div class="section summary">
                    <div class="section-title">🎯 Clinical Summary</div>
                    <pre style="white-space: pre-wrap; font-family: inherit;">{system2_output}</pre>
                </div>
                
                <div class="section">
                    <div class="section-title">💬 Patient Follow-Up Conversation</div>
                    <pre style="white-space: pre-wrap; font-family: inherit;">{chat_history}</pre>
                </div>
                
                <div class="section">
                    <div class="section-title">📊 Initial Session Analysis</div>
                    <pre style="white-space: pre-wrap; font-family: inherit;">{system1_output}</pre>
                </div>
                
                <div class="footer">
                    <p><strong>Appointment Follow Up System</strong></p>
                    <p>This is an automated clinical summary generated through AI-assisted analysis.</p>
                    <p><em>Please review all information carefully and apply professional judgment.</em></p>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Create email message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f'Clinical Summary Report - {datetime.now().strftime("%m/%d/%Y")}'
        msg['From'] = os.getenv('SENDER_EMAIL', 'noreply@appointmentfollowup.com')
        msg['To'] = therapist_email
        
        # Attach HTML content
        html_part = MIMEText(email_body, 'html')
        msg.attach(html_part)
        
        # Save email to file as backup
        email_file_path = os.path.join('outputs', f'email_{session_id}.html')
        with open(email_file_path, 'w', encoding='utf-8') as f:
            f.write(email_body)
        
        print(f"\n✓ Email content saved to: {email_file_path}")
        
        # Send actual email via Gmail SMTP
        sender_email = os.getenv('SENDER_EMAIL')
        sender_password = os.getenv('SENDER_EMAIL_PASSWORD')
        
        if sender_email and sender_password:
            try:
                print(f"📧 Attempting to send email to: {therapist_email}")
                with smtplib.SMTP('smtp.gmail.com', 587) as server:
                    server.starttls()
                    server.login(sender_email, sender_password)
                    server.send_message(msg)
                print(f"✓ Email sent successfully to: {therapist_email}")
                email_sent = True
            except Exception as email_error:
                print(f"⚠️ Failed to send email: {str(email_error)}")
                print(f"📄 Email saved to file instead: {email_file_path}")
                email_sent = False
        else:
            print("⚠️ Email credentials not configured. Email saved to file only.")
            print("💡 Set SENDER_EMAIL and SENDER_EMAIL_PASSWORD in .env to enable email sending")
            email_sent = False
        
        return jsonify({
            'success': True,
            'message': f'Clinical summary sent to {therapist_email}' if email_sent else f'Clinical summary saved (email not configured)',
            'email_saved': email_file_path,
            'email_sent': email_sent
        })
    
    except Exception as e:
        print(f"\n❌ Error sending email: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Error sending email: {str(e)}'}), 500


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

