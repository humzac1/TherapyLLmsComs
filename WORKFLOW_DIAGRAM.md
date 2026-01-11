# Visual Workflow Diagram

## Complete Three-Stage Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER UPLOADS PDF                            │
│                    (Therapy Session Transcript)                     │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        STAGE 1: SYSTEM 1                            │
│                     (Initial Analysis - 30-60s)                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │          Master/Orchestrator Agent                        │    │
│  │  • Extracts PDF content                                   │    │
│  │  • Analyzes therapy session                               │    │
│  │  • Delegates tasks to sub-agents                          │    │
│  └──────────────────────┬────────────────────────────────────┘    │
│                         │                                          │
│         ┌───────────────┼───────────────┐                         │
│         ▼               ▼               ▼                         │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐                      │
│  │Sub-Agent │   │Sub-Agent │   │Sub-Agent │                      │
│  │    1     │   │    2     │   │    3     │                      │
│  │  Goals   │   │Challenges│   │ Speech   │                      │
│  │          │   │          │   │ Patterns │                      │
│  └────┬─────┘   └────┬─────┘   └────┬─────┘                      │
│       │              │              │                             │
│       └──────────────┼──────────────┘                             │
│                      ▼                                             │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │    Master Agent - Final Synthesis                         │    │
│  │  • Combines all sub-agent outputs                         │    │
│  │  • Creates comprehensive analysis                         │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                     │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   System 1 Output      │
                    │  • Goals identified    │
                    │  • Challenges noted    │
                    │  • Patterns analyzed   │
                    │  • Initial insights    │
                    └────────────┬───────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     STAGE 2: CHAT INTERFACE                         │
│                  (Patient Conversation - 5-15min)                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │              ChatAgent Initialization                     │    │
│  │  • Receives System 1 output as context                    │    │
│  │  • Understands themes, concerns, patterns                 │    │
│  │  • Ready to engage with patient                           │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │                 Chat Interface Appears                    │    │
│  │                                                           │    │
│  │  Assistant: "Hello! I've reviewed your therapy session   │    │
│  │             transcript. How are you feeling right now?"  │    │
│  │                                                           │    │
│  │  Patient:   "I'm feeling overwhelmed..."                 │    │
│  │                                                           │    │
│  │  Assistant: "It's understandable to feel overwhelmed.    │    │
│  │             Let's explore what's most present for you."  │    │
│  │                                                           │    │
│  │  Patient:   "The work stress is keeping me up..."        │    │
│  │                                                           │    │
│  │  [Conversation continues...]                             │    │
│  │                                                           │    │
│  │  [Patient clicks "Complete Conversation"]                │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                     │
│  Key Features:                                                      │
│  ✓ Context-aware responses                                         │
│  ✓ Empathetic, therapeutic tone                                    │
│  ✓ Open-ended questions                                            │
│  ✓ Patient-controlled pacing                                       │
│  ✓ No time limits                                                  │
│                                                                     │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   Chat History         │
                    │  • Full conversation   │
                    │  • Patient reflections │
                    │  • Clarifications      │
                    │  • Current feelings    │
                    └────────────┬───────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │  Combined Input        │
                    │  ┌──────────────────┐  │
                    │  │ System 1 Output  │  │
                    │  │       +          │  │
                    │  │  Chat History    │  │
                    │  └──────────────────┘  │
                    └────────────┬───────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        STAGE 3: SYSTEM 2                            │
│                  (Clinical Summary - 30-60s)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │          Master/Orchestrator Agent                        │    │
│  │  • Receives System 1 output                               │    │
│  │  • Receives complete chat history                         │    │
│  │  • Analyzes combined context                              │    │
│  │  • Delegates synthesis tasks                              │    │
│  └──────────────────────┬────────────────────────────────────┘    │
│                         │                                          │
│         ┌───────────────┼───────────────┐                         │
│         ▼               ▼               ▼                         │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐                      │
│  │Sub-Agent │   │Sub-Agent │   │Sub-Agent │                      │
│  │    1     │   │    2     │   │    3     │                      │
│  │  Action  │   │   Risk   │   │Measurement│                     │
│  │  Plans   │   │Assessment│   │ Strategy │                      │
│  └────┬─────┘   └────┬─────┘   └────┬─────┘                      │
│       │              │              │                             │
│       └──────────────┼──────────────┘                             │
│                      ▼                                             │
│  ┌───────────────────────────────────────────────────────────┐    │
│  │    Master Agent - Comprehensive Synthesis                 │    │
│  │  • Integrates transcript analysis                         │    │
│  │  • Incorporates patient conversation                      │    │
│  │  • Creates holistic clinical summary                      │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                     │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        FINAL RESULTS                                │
│                     (Three-Tab Display)                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────┬─────────────┬─────────────┐                      │
│  │  System 1   │    Chat     │  System 2   │                      │
│  │  Analysis   │   History   │   Summary   │                      │
│  └─────────────┴─────────────┴─────────────┘                      │
│                                                                     │
│  Tab 1: Initial Therapy Session Analysis                           │
│  • Patient goals identified                                        │
│  • Challenges and obstacles noted                                  │
│  • Speech patterns analyzed                                        │
│  • Initial therapeutic insights                                    │
│                                                                     │
│  Tab 2: Follow-Up Conversation                                     │
│  • Complete chat transcript                                        │
│  • Patient reflections                                             │
│  • Clarifications made                                             │
│  • Current emotional state                                         │
│                                                                     │
│  Tab 3: Comprehensive Clinical Summary                             │
│  • Integrated analysis (transcript + chat)                         │
│  • Action plans with timelines                                     │
│  • Risk assessment and mitigation                                  │
│  • Progress measurement strategy                                   │
│  • Holistic therapeutic recommendations                            │
│                                                                     │
│  [Download] [Download] [Download]                                  │
│                                                                     │
│  [Analyze Another PDF]                                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
┌──────────┐
│   PDF    │
│  Upload  │
└────┬─────┘
     │
     ▼
┌────────────────┐
│  System 1      │──────┐
│  Processing    │      │
└────┬───────────┘      │
     │                  │
     ▼                  │
┌────────────────┐      │
│  System 1      │      │
│  Output        │──────┼────────┐
└────┬───────────┘      │        │
     │                  │        │
     ▼                  │        │
┌────────────────┐      │        │
│  ChatAgent     │◄─────┘        │
│  Initialize    │               │
└────┬───────────┘               │
     │                           │
     ▼                           │
┌────────────────┐               │
│  Patient       │               │
│  Conversation  │               │
└────┬───────────┘               │
     │                           │
     ▼                           │
┌────────────────┐               │
│  Chat          │               │
│  History       │───────────────┼────────┐
└────────────────┘               │        │
                                 │        │
                                 ▼        ▼
                            ┌────────────────────┐
                            │  Combined Input    │
                            │  • System 1 Output │
                            │  • Chat History    │
                            └────────┬───────────┘
                                     │
                                     ▼
                            ┌────────────────┐
                            │  System 2      │
                            │  Processing    │
                            └────────┬───────┘
                                     │
                                     ▼
                            ┌────────────────┐
                            │  System 2      │
                            │  Output        │
                            └────────────────┘
```

## User Journey Map

```
1. UPLOAD
   User Action: Drag & drop PDF
   System: Validates file
   Duration: < 1 second
   ↓

2. SYSTEM 1 ANALYSIS
   User Action: Wait
   System: Processes transcript
   Duration: 30-60 seconds
   Progress: [████████░░░░] 33%
   ↓

3. CHAT APPEARS
   User Action: Read greeting
   System: Shows chat interface
   Duration: Instant
   Progress: [████████████░] 66%
   ↓

4. CONVERSATION
   User Action: Type & send messages
   System: Responds empathetically
   Duration: 5-15 minutes
   Messages: 5-10 exchanges
   ↓

5. COMPLETE CHAT
   User Action: Click "Complete"
   System: Prepares for System 2
   Duration: < 1 second
   ↓

6. SYSTEM 2 PROCESSING
   User Action: Wait
   System: Generates summary
   Duration: 30-60 seconds
   Progress: [████████████████] 100%
   ↓

7. VIEW RESULTS
   User Action: Switch between tabs
   System: Displays all outputs
   Duration: Instant
   Options: Download, Analyze Another
```

## Technical Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   HTML       │  │  JavaScript  │  │     CSS      │     │
│  │  Template    │  │   (main.js)  │  │  (style.css) │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                             │
│  Features:                                                  │
│  • Drag & drop upload                                       │
│  • Real-time chat interface                                 │
│  • Progress indicators                                      │
│  • Three-tab results view                                   │
│  • Responsive design                                        │
│                                                             │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/JSON
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                        BACKEND                              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Flask Application (app.py)              │  │
│  │                                                      │  │
│  │  Endpoints:                                          │  │
│  │  • POST /upload        → System 1 + Init Chat       │  │
│  │  • POST /chat/send     → Process message            │  │
│  │  • POST /chat/complete → System 2                   │  │
│  │  • GET  /download/*    → Download outputs           │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │            Session Management                        │  │
│  │                                                      │  │
│  │  chat_sessions = {                                   │  │
│  │    session_id: ChatAgent instance                    │  │
│  │  }                                                   │  │
│  │                                                      │  │
│  │  system_outputs = {                                  │  │
│  │    session_id: {                                     │  │
│  │      system1_output,                                 │  │
│  │      chat_history,                                   │  │
│  │      system2_output                                  │  │
│  │    }                                                 │  │
│  │  }                                                   │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
└────────────────────────┬────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ MasterAgent │  │ ChatAgent   │  │MasterAgent  │
│  (System 1) │  │  (Chat)     │  │ (System 2)  │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       ▼                ▼                ▼
┌─────────────────────────────────────────────────┐
│              OpenAI GPT-4 API                   │
└─────────────────────────────────────────────────┘
```

## Session Lifecycle

```
┌──────────────────────────────────────────────────────┐
│                  Session Created                     │
│  • UUID generated                                    │
│  • System 1 runs                                     │
│  • ChatAgent initialized                             │
│  • Stored in chat_sessions{}                         │
└─────────────────────┬────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────────┐
│                  Session Active                      │
│  • Messages sent/received                            │
│  • Conversation history grows                        │
│  • Session data updated                              │
└─────────────────────┬────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────────┐
│                Session Completing                    │
│  • Chat history formatted                            │
│  • Combined input created                            │
│  • System 2 runs                                     │
└─────────────────────┬────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────────┐
│                 Session Complete                     │
│  • All outputs available                             │
│  • Results displayed                                 │
│  • Session remains in memory                         │
│  • (Until server restart)                            │
└──────────────────────────────────────────────────────┘
```

## Message Flow Sequence

```
Patient                 Frontend               Backend              ChatAgent          OpenAI
  │                        │                      │                    │                │
  │  Type message          │                      │                    │                │
  │───────────────────────>│                      │                    │                │
  │                        │                      │                    │                │
  │  Click Send            │                      │                    │                │
  │───────────────────────>│                      │                    │                │
  │                        │                      │                    │                │
  │                        │  POST /chat/send     │                    │                │
  │                        │─────────────────────>│                    │                │
  │                        │                      │                    │                │
  │                        │                      │  send_message()    │                │
  │                        │                      │───────────────────>│                │
  │                        │                      │                    │                │
  │                        │                      │                    │  API call      │
  │                        │                      │                    │───────────────>│
  │                        │                      │                    │                │
  │                        │                      │                    │  Response      │
  │                        │                      │                    │<───────────────│
  │                        │                      │                    │                │
  │                        │                      │  Response          │                │
  │                        │                      │<───────────────────│                │
  │                        │                      │                    │                │
  │                        │  JSON response       │                    │                │
  │                        │<─────────────────────│                    │                │
  │                        │                      │                    │                │
  │  Display response      │                      │                    │                │
  │<───────────────────────│                      │                    │                │
  │                        │                      │                    │                │
```

---

This visual guide helps understand the complete workflow, data flow, and technical architecture of the three-stage system with interactive chat.

