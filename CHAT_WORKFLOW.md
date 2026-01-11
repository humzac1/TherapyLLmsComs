# Chat-Enhanced Workflow Documentation

## Overview

The system has been enhanced with an interactive chat step between System 1 and System 2, creating a three-stage workflow:

1. **System 1**: Initial therapy session analysis
2. **Chat Interface**: Interactive follow-up conversation with the patient
3. **System 2**: Comprehensive clinical summary incorporating both analysis and chat history

## Workflow Architecture

### Stage 1: Initial Analysis (System 1)
- PDF transcript is uploaded and processed
- Master Agent coordinates 3 sub-agents to analyze the therapy session
- Output includes key themes, concerns, and initial insights
- Session ID is generated for tracking

### Stage 2: Patient Chat Interface
- **Chat Agent** is initialized with System 1 output as context
- Patient engages in a therapeutic follow-up conversation
- The agent:
  - Asks clarifying questions based on initial analysis
  - Explores identified themes in depth
  - Provides empathetic, supportive responses
  - Maintains conversation history
- Patient can chat as long as needed before completing

### Stage 3: Final Clinical Summary (System 2)
- Triggered when patient completes the chat
- Receives **both** System 1 output and complete chat history
- Master Agent System 2 synthesizes:
  - Initial session analysis
  - Follow-up conversation insights
  - Deeper understanding from patient engagement
- Produces comprehensive clinical summary for therapist

## Technical Implementation

### New Components

#### 1. ChatAgent (`chat_agent.py`)
```python
class ChatAgent:
    - Initialized with System 1 output as context
    - Maintains conversation history
    - Provides empathetic therapeutic responses
    - Formats conversation for System 2 input
```

#### 2. Backend Endpoints (`app.py`)

**POST /upload**
- Processes PDF through System 1
- Returns session_id and system1_output
- Initializes ChatAgent for the session

**POST /chat/send**
- Accepts: session_id, message
- Returns: assistant response
- Maintains conversation in memory

**POST /chat/complete**
- Accepts: session_id
- Combines System 1 output + chat history
- Processes through System 2
- Returns: system2_output, chat_history

#### 3. Frontend Updates

**HTML (`templates/index.html`)**
- Added chat section with message display
- Chat input with send button
- "Complete Conversation" button
- Updated progress steps (Analysis → Chat → Summary)
- Added chat history tab in results

**JavaScript (`static/js/main.js`)**
- Session management (session_id tracking)
- Real-time message sending/receiving
- Chat UI updates (user/assistant messages)
- Enter key support for sending messages
- Progress animation for each stage

**CSS (`static/css/style.css`)**
- Chat container styling
- Message bubbles (user vs assistant)
- Input field and send button
- Responsive design for mobile
- Smooth animations

## User Experience Flow

1. **Upload PDF**
   - User drags/drops therapy transcript
   - System processes through initial analysis
   - Progress bar shows "System 1: Analysis"

2. **Chat Interface Appears**
   - Assistant greets patient with context-aware message
   - Patient can ask questions, share feelings, explore themes
   - Conversation flows naturally with empathetic responses
   - Patient controls when to complete (no time limit)

3. **Complete & Generate Summary**
   - Patient clicks "Complete Conversation & Generate Final Summary"
   - System 2 processes combined inputs
   - Progress bar shows "Final Summary"

4. **View Results**
   - Three tabs available:
     - System 1: Initial Analysis
     - Chat History: Full conversation
     - System 2: Clinical Summary
   - All outputs downloadable

## Key Features

### Contextual Chat
- Chat agent has full context from System 1 analysis
- Can reference specific themes, concerns, patterns identified
- Asks targeted follow-up questions

### Flexible Conversation
- No message limits
- Patient-controlled pacing
- Can explore multiple topics
- Natural conversation flow

### Enhanced Clinical Summary
- System 2 receives richer context
- Incorporates patient's own words and reflections
- Identifies patterns across transcript + conversation
- More comprehensive therapeutic insights

## Data Flow

```
PDF Upload
    ↓
System 1 (Master + 3 Sub-Agents)
    ↓
Initial Analysis Output
    ↓
ChatAgent (contexted with System 1)
    ↓
Patient Conversation
    ↓
System 2 (Master + 3 Sub-Agents)
    ↓
    ← System 1 Output
    ← Chat History
    ↓
Final Clinical Summary
```

## Session Management

- Each upload creates unique session_id (UUID)
- Sessions stored in memory (chat_sessions dict)
- System outputs stored separately (system_outputs dict)
- Session persists until server restart
- Future enhancement: Database persistence

## Configuration

All agent behaviors configured in `config.py`:
- Model: GPT-4 (configurable)
- Temperature: 0.7 (balanced creativity/consistency)
- Max tokens: 4000
- System prompts for all agents

## API Reference

### Upload Endpoint
```
POST /upload
Content-Type: multipart/form-data

Request:
- file: PDF file

Response:
{
  "success": true,
  "session_id": "uuid-string",
  "system1_output": "analysis text",
  "message": "success message"
}
```

### Chat Send Endpoint
```
POST /chat/send
Content-Type: application/json

Request:
{
  "session_id": "uuid-string",
  "message": "patient message"
}

Response:
{
  "success": true,
  "response": "assistant response"
}
```

### Chat Complete Endpoint
```
POST /chat/complete
Content-Type: application/json

Request:
{
  "session_id": "uuid-string"
}

Response:
{
  "success": true,
  "system2_output": "clinical summary",
  "chat_history": "formatted conversation",
  "message": "success message"
}
```

## Security Considerations

- Session IDs are UUIDs (non-guessable)
- File size limited to 50MB
- Only PDF files accepted
- Input validation on all endpoints
- HTTPS recommended for production
- Consider adding session timeouts
- Implement user authentication for production

## Future Enhancements

1. **Persistence**
   - Database storage for sessions
   - Resume conversations across sessions
   - Historical analysis tracking

2. **Advanced Features**
   - Voice input/output for chat
   - Multi-language support
   - Real-time typing indicators
   - Message editing/deletion

3. **Analytics**
   - Conversation metrics
   - Engagement tracking
   - Therapeutic outcome correlations

4. **Collaboration**
   - Therapist can review chat in real-time
   - Supervisor oversight capabilities
   - Multi-patient session management

## Troubleshooting

### Chat not appearing
- Check browser console for errors
- Verify session_id is returned from upload
- Ensure System 1 completed successfully

### Messages not sending
- Check network tab for API errors
- Verify session_id is valid
- Check server logs for backend errors

### System 2 not processing
- Ensure chat has at least one exchange
- Check combined input file creation
- Verify System 2 agent initialization

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export OPENAI_API_KEY="your-key-here"
export SECRET_KEY="your-secret-key"

# Run the application
python app.py

# Access at http://localhost:5000
```

## Testing

1. Upload sample therapy transcript PDF
2. Wait for System 1 to complete
3. Engage in chat conversation (3-5 messages recommended)
4. Complete conversation
5. Review all three outputs in results tabs

## Support

For issues or questions:
- Check server logs in terminal
- Review browser console for frontend errors
- Verify OpenAI API key is valid and has credits
- Ensure all dependencies are installed

