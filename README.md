# Dual Multi-Agent Orchestration System

A sophisticated dual-system multi-agent architecture powered by OpenAI's GPT models. System 1 analyzes therapy session transcripts through specialized sub-agents, then System 2 creates actionable implementation strategies based on System 1's output.

## System Architecture

```
PDF Document (Therapy Transcript)
         ↓
┌────────────────────────────────────────┐
│        SYSTEM 1: ANALYSIS              │
│                                        │
│    Master/Orchestrator Agent           │
│              ↓                         │
│    ├─→ Sub-Agent 1 (Goals)            │
│    ├─→ Sub-Agent 2 (Challenges)       │
│    └─→ Sub-Agent 3 (Speech Patterns)  │
│              ↓                         │
│    Master Agent (Synthesis)            │
└────────────────────────────────────────┘
         ↓
    output.txt
         ↓
┌────────────────────────────────────────┐
│        SYSTEM 2: STRATEGY              │
│                                        │
│    Master/Orchestrator Agent           │
│              ↓                         │
│    ├─→ Sub-Agent 1 (Action Plans)     │
│    ├─→ Sub-Agent 2 (Risk Assessment)  │
│    └─→ Sub-Agent 3 (Measurement)      │
│              ↓                         │
│    Master Agent (Implementation Guide) │
└────────────────────────────────────────┘
         ↓
    output_system2.txt
```

## Features

### System 1: Therapy Session Analysis
- **Master/Orchestrator Agent**: Analyzes PDF transcripts and coordinates sub-agents
- **3 Specialized Sub-Agents**:
  - **Sub-Agent 1**: Goals Agent (identifies patient goals)
  - **Sub-Agent 2**: Challenges Agent (identifies obstacles and difficulties)
  - **Sub-Agent 3**: Speech Patterns Agent (analyzes communication patterns)
- **Output**: Comprehensive analysis with goals, challenges, patterns, and initial recommendations

### System 2: Implementation Strategy
- **Master/Orchestrator Agent**: Takes System 1 output and creates actionable plans
- **3 Specialized Sub-Agents**:
  - **Sub-Agent 1**: Action Plans Agent (creates specific action steps with timelines)
  - **Sub-Agent 2**: Risk Assessment Agent (identifies risks and mitigation strategies)
  - **Sub-Agent 3**: Measurement Strategy Agent (designs progress tracking framework)
- **Output**: Detailed implementation guide with action plans, risk management, and metrics

### Key Capabilities
- **Fully Customizable System Prompts**: All 8 agents (2 masters + 6 sub-agents) have dedicated prompts in `config.py`
- **Sequential Processing**: System 1 output automatically feeds into System 2
- **Flexible Execution**: Run both systems together or independently
- **PDF Processing**: Automatic text extraction from therapy transcripts
- **Structured Outputs**: Well-organized reports saved to separate files

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Required packages:
- `openai` - OpenAI API client
- `python-dotenv` - Environment variable management
- `pypdf` - PDF text extraction

### 2. Configure OpenAI API Key

Create a `.env` file in the project root:

```bash
touch .env
```

Add your OpenAI API key:

```
OPENAI_API_KEY=your_actual_api_key_here
```

**Important**: Never commit your `.env` file to version control.

### 3. Customize System Prompts (Optional)

Open `config.py` to modify any of the 8 agent system prompts:

**System 1 Prompts:**
- `MASTER_SYSTEM_PROMPT` - System 1 master orchestrator
- `SUB_AGENT_1_SYSTEM_PROMPT` - Goals Agent
- `SUB_AGENT_2_SYSTEM_PROMPT` - Challenges Agent
- `SUB_AGENT_3_SYSTEM_PROMPT` - Speech Patterns Agent

**System 2 Prompts:**
- `MASTER_SYSTEM_2_PROMPT` - System 2 master orchestrator
- `SUB_AGENT_SYSTEM_2_1_PROMPT` - Action Plans Agent
- `SUB_AGENT_SYSTEM_2_2_PROMPT` - Risk Assessment Agent
- `SUB_AGENT_SYSTEM_2_3_PROMPT` - Measurement Strategy Agent

You can also adjust:
- `OPENAI_MODEL` - The GPT model to use (default: "gpt-4-turbo-preview")
- `TEMPERATURE` - Response creativity (0.0-1.0)
- `MAX_TOKENS` - Maximum response length

## Usage

### 1. Prepare Your PDF

Place your therapy session transcript PDF in an accessible location.

### 2. Configure main.py

Open `main.py` and adjust the configuration section:

```python
# System 1: PDF Input Path
PDF_PATH = "/path/to/your/therapy_transcript.pdf"

# Control which systems to run
RUN_SYSTEM_1 = True   # Set to False to skip System 1
RUN_SYSTEM_2 = True   # Set to False to run only System 1
```

### 3. Run the System

```bash
python main.py
```

Or if `pip` installed Python 3 separately:

```bash
python3 main.py
```

### Execution Flow

**When both systems run:**
1. System 1 processes the PDF transcript
2. System 1 extracts goals, challenges, and speech patterns
3. System 1 saves analysis to `output.txt`
4. System 2 reads `output.txt`
5. System 2 creates action plans, risk assessments, and metrics
6. System 2 saves implementation guide to `output_system2.txt`

**Running independently:**
- Set `RUN_SYSTEM_1 = False` to use existing `output.txt` and only run System 2
- Set `RUN_SYSTEM_2 = False` to only analyze the transcript without creating implementation plans

## File Structure

```
agentsHackathonLocal/
├── main.py                      # Main execution script (CONFIGURE HERE)
├── config.py                    # All system prompts (CUSTOMIZE HERE)
│
├── master_agent.py              # System 1 master orchestrator
├── master_agent_system2.py      # System 2 master orchestrator
├── sub_agent.py                 # Generic sub-agent class (used by both systems)
│
├── requirements.txt             # Python dependencies
├── .env                         # API key configuration (CREATE THIS)
├── .gitignore                   # Git ignore rules
│
├── output.txt                   # System 1 output (generated)
├── output_system2.txt           # System 2 output (generated)
└── README.md                    # This file
```

## Customization Guide

### Adding More Sub-Agents to Either System

**For System 1:**

1. Add a new system prompt in `config.py`:
   ```python
   SUB_AGENT_4_SYSTEM_PROMPT = """
   Your custom prompt here...
   """
   ```

2. Update `master_agent.py` imports and initialization:
   ```python
   from config import (..., SUB_AGENT_4_SYSTEM_PROMPT)
   
   # In __init__:
   self.sub_agents = [
       SubAgent(1, SUB_AGENT_1_SYSTEM_PROMPT),
       SubAgent(2, SUB_AGENT_2_SYSTEM_PROMPT),
       SubAgent(3, SUB_AGENT_3_SYSTEM_PROMPT),
       SubAgent(4, SUB_AGENT_4_SYSTEM_PROMPT),  # New
   ]
   ```

3. Update task parsing and coordination methods to handle `TASK_4`

**For System 2:**

Follow the same process but edit `master_agent_system2.py` and use `SUB_AGENT_SYSTEM_2_4_PROMPT`.

### Changing Models

Edit `config.py`:

```python
# For best quality (most expensive)
OPENAI_MODEL = "gpt-4"

# For balanced performance and cost (recommended)
OPENAI_MODEL = "gpt-4-turbo-preview"  # Default

# For faster/cheaper processing
OPENAI_MODEL = "gpt-3.5-turbo"
```

### Adjusting Output Length

Modify `MAX_TOKENS` in `config.py`:

```python
MAX_TOKENS = 4096  # Default
MAX_TOKENS = 8192  # Longer responses
MAX_TOKENS = 2048  # Shorter responses
```

### Processing Different Document Types

To process non-PDF documents:

1. **For text files**: Modify System 1's `extract_pdf_content()` method in `master_agent.py`
2. **For Word docs**: Add `python-docx` to requirements and update extraction logic
3. **For images**: Add OCR capability with `pytesseract`

## API Call Costs

**System 1**: 5 API calls per execution
- 1 for master initial analysis
- 3 for sub-agents
- 1 for master final synthesis

**System 2**: 5 API calls per execution
- 1 for master initial analysis
- 3 for sub-agents
- 1 for master final synthesis

**Total when running both**: 10 API calls

Estimated cost with GPT-4-turbo-preview: $0.20-0.60 per full execution (depends on transcript length and response sizes)

## Troubleshooting

### Common Issues

1. **"Error: No API key provided"**
   - Ensure `.env` file exists in project root
   - Verify `OPENAI_API_KEY` is set correctly
   - Check for typos in the variable name

2. **"Error extracting PDF"**
   - Verify PDF path is correct in `main.py`
   - Ensure PDF file exists and is readable
   - Try using absolute path instead of relative path
   - Check if PDF contains actual text (not just scanned images)

3. **"Rate limit exceeded"**
   - Too many API calls too quickly
   - Wait a few moments and try again
   - Consider upgrading your OpenAI plan

4. **"Error reading text file" (System 2)**
   - Ensure System 1 ran successfully first
   - Check that `output.txt` exists
   - Verify file permissions

5. **Import errors**
   - Run `pip install -r requirements.txt` again
   - Ensure Python 3.8+ is installed
   - Try `pip3` instead of `pip`

### Debug Mode

Both systems print detailed progress information:
- File extraction status
- Agent processing stages
- Task delegation confirmation
- Synthesis completion

Check console output to identify which stage is failing.

### Running Systems Independently

**To re-run only System 2** (after System 1 already completed):
```python
# In main.py
RUN_SYSTEM_1 = False  # Skip System 1
RUN_SYSTEM_2 = True   # Run System 2 with existing output.txt
```

**To run only System 1** (analysis without implementation):
```python
# In main.py
RUN_SYSTEM_1 = True   # Run System 1
RUN_SYSTEM_2 = False  # Skip System 2
```

## Use Cases

### Primary: Therapy Session Analysis
- Analyze therapy transcripts for goals, challenges, and patterns
- Create actionable treatment plans with timelines
- Track progress with concrete metrics

### Other Potential Uses
- **Business Meetings**: Extract action items, risks, and success metrics
- **Research Interviews**: Identify themes, challenges, and next steps
- **Educational Content**: Break down learning objectives and assessment strategies
- **Project Planning**: Analyze requirements and create implementation roadmaps

Simply modify the system prompts in `config.py` to suit your use case.

## Security Notes

- Never commit `.env` file to version control
- Never share your OpenAI API key publicly
- Keep API key secure and rotate if exposed
- Monitor OpenAI usage dashboard for unexpected charges
- Review generated content before using in clinical settings

## Best Practices

1. **Start with default prompts** - Test the system before customizing
2. **Review outputs critically** - AI analysis is not a substitute for professional judgment
3. **Iterate on prompts** - Refine system prompts based on output quality
4. **Monitor costs** - Track API usage especially during development
5. **Version control prompts** - Keep history of prompt changes for reproducibility

## Technical Details

- **Language**: Python 3.8+
- **Primary Framework**: OpenAI API (GPT-4-turbo-preview)
- **Architecture**: Multi-agent orchestration with sequential system chaining
- **Concurrency**: Sub-agents process independently (parallel API calls possible)
- **Error Handling**: Graceful degradation with informative error messages

## License

This project is provided as-is for your use and modification.

## Support

For issues related to:
- **OpenAI API**: https://platform.openai.com/docs
- **PDF Processing**: Ensure PDFs contain text (not scanned images)
- **System Prompts**: Experiment with different phrasings for better results
- **Architecture**: Both systems use identical orchestration patterns for consistency

---

**Note**: This system is designed for therapeutic analysis but the architecture is flexible enough to adapt to any domain requiring multi-perspective analysis and strategic planning.
