"""
Chat Agent Implementation
Facilitates conversation with the patient after initial system analysis.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from typing import List, Dict
from config import TEMPERATURE, MAX_TOKENS, OPENAI_MODEL

# Load environment variables
load_dotenv()


class ChatAgent:
    """
    A chat agent that converses with patients using System 1 output as context.
    """
    
    def __init__(self, system1_output: str, pdf_content: str = None):
        """
        Initialize the chat agent with context from System 1 analysis and original transcript.
        
        Args:
            system1_output: The output from System 1 to use as context
            pdf_content: The original parsed PDF transcript content (optional)
        """
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.system1_output = system1_output
        self.pdf_content = pdf_content
        self.conversation_history: List[Dict[str, str]] = []
        
        # Create the system prompt with System 1 context and original transcript
        transcript_section = ""
        if pdf_content:
            transcript_section = f"""
ORIGINAL THERAPY SESSION TRANSCRIPT:
{pdf_content}

---
"""
        
        self.system_prompt = f"""You are a compassionate and empathetic therapeutic assistant. 
You have access to both the original therapy session transcript AND an initial analysis 
of the session.

{transcript_section}
CONTEXT FROM INITIAL ANALYSIS:
{system1_output}

Your role is to:
1. Engage in a supportive follow-up conversation with the patient
2. Ask clarifying questions based on the initial analysis and original transcript
3. Explore themes and concerns identified in the session
4. Help the patient reflect on their experiences
5. Reference specific moments from the original session when relevant
6. Provide a safe, non-judgmental space for discussion

Guidelines:
- Be warm, empathetic, and professional
- Ask open-ended questions to encourage elaboration
- Validate the patient's feelings and experiences
- You can reference specific things the patient said in the original session
- Use the original transcript to ground your questions in actual patient statements
- Do not provide diagnoses or medical advice
- Keep responses concise and focused (2-4 sentences typically)
- Build on the insights from the initial analysis to deepen understanding
"""
        
        print("Chat Agent initialized with System 1 context.")
    
    def send_message(self, user_message: str) -> str:
        """
        Process a user message and generate a response.
        
        Args:
            user_message: The message from the patient
            
        Returns:
            The agent's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            # Create messages array with system prompt and conversation history
            messages = [
                {"role": "system", "content": self.system_prompt}
            ] + self.conversation_history
            
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            
            assistant_message = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            error_msg = f"Error in Chat Agent: {str(e)}"
            print(error_msg)
            return "I apologize, but I'm having trouble responding right now. Please try again."
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """
        Get the full conversation history.
        
        Returns:
            List of message dictionaries with role and content
        """
        return self.conversation_history
    
    def get_formatted_history(self) -> str:
        """
        Get the conversation history formatted as a string.
        
        Returns:
            Formatted conversation history
        """
        formatted = []
        for msg in self.conversation_history:
            role = "Patient" if msg["role"] == "user" else "Therapist Assistant"
            formatted.append(f"{role}: {msg['content']}")
        
        return "\n\n".join(formatted)

