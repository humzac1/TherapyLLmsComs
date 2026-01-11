# Quick Start Guide

## Setup (One-time)

1. **Install dependencies** (already done):
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Create `.env` file** with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Running the Systems

### Run Both Systems (Recommended)

```bash
python3 main.py
```

This will:
1. ✅ System 1: Analyze PDF → save to `output.txt`
2. ✅ System 2: Process `output.txt` → save to `output_system2.txt`

### Run Only System 1 (Analysis Only)

In `main.py`, set:
```python
RUN_SYSTEM_1 = True
RUN_SYSTEM_2 = False
```

Then run:
```bash
python3 main.py
```

### Run Only System 2 (Skip PDF Analysis)

If `output.txt` already exists, you can skip System 1:

In `main.py`, set:
```python
RUN_SYSTEM_1 = False
RUN_SYSTEM_2 = True
```

Then run:
```bash
python3 main.py
```

## Customization Points

### 1. PDF Path (main.py)
```python
PDF_PATH = "/path/to/your/document.pdf"
```

### 2. System Prompts (config.py)

**System 1** (Analysis):
- `MASTER_SYSTEM_PROMPT` - Main orchestrator
- `SUB_AGENT_1_SYSTEM_PROMPT` - Goals Agent
- `SUB_AGENT_2_SYSTEM_PROMPT` - Challenges Agent
- `SUB_AGENT_3_SYSTEM_PROMPT` - Speech Patterns Agent

**System 2** (Strategy):
- `MASTER_SYSTEM_2_PROMPT` - Main orchestrator
- `SUB_AGENT_SYSTEM_2_1_PROMPT` - Action Plans Agent
- `SUB_AGENT_SYSTEM_2_2_PROMPT` - Risk Assessment Agent
- `SUB_AGENT_SYSTEM_2_3_PROMPT` - Measurement Strategy Agent

### 3. Model Settings (config.py)
```python
OPENAI_MODEL = "gpt-4-turbo-preview"  # Change model
TEMPERATURE = 0.6                      # Adjust creativity
MAX_TOKENS = 4096                      # Adjust response length
```

## Output Files

- **`output.txt`** - System 1 results (goals, challenges, speech patterns)
- **`output_system2.txt`** - System 2 results (action plans, risk assessment, metrics)

## System Architecture

```
SYSTEM 1: ANALYSIS              SYSTEM 2: STRATEGY
PDF Input                       output.txt Input
    ↓                               ↓
Master Agent                    Master Agent
    ↓                               ↓
┌───┴───┐                      ┌────┴────┐
│ │ │ │                        │ │ │ │
1 2 3 Sub-Agents               1 2 3 Sub-Agents
│ │ │ │                        │ │ │ │
└───┬───┘                      └────┬────┘
    ↓                               ↓
Master Synthesis               Master Synthesis
    ↓                               ↓
output.txt                     output_system2.txt
```

## Cost Estimate

- **System 1**: 5 API calls (~$0.10-0.30)
- **System 2**: 5 API calls (~$0.10-0.30)
- **Both**: 10 API calls (~$0.20-0.60)

*Costs vary based on document length and response sizes*

## Troubleshooting

**No API key error?**
- Check `.env` file exists
- Verify `OPENAI_API_KEY=...` is set

**PDF error?**
- Check PDF path is correct
- Ensure PDF contains text (not scanned images)

**System 2 can't find output.txt?**
- Run System 1 first to generate `output.txt`

## Need Help?

See `README.md` for detailed documentation.

