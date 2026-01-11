"""
Sub-Agent Implementation
Each sub-agent receives instructions from the master agent and returns specialized output.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from config import TEMPERATURE, MAX_TOKENS, OPENAI_MODEL

# Load environment variables
load_dotenv()


class SubAgent:
    """
    A specialized sub-agent that processes tasks delegated by the master agent.
    """
    
    def __init__(self, agent_id: int, system_prompt: str):
        """
        Initialize a sub-agent.
        
        Args:
            agent_id: Unique identifier for the agent
            system_prompt: The system prompt defining the agent's role and behavior
        """
        self.agent_id = agent_id
        self.system_prompt = system_prompt
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
    def process(self, task: str) -> str:
        """
        Process a task assigned by the master agent.
        
        Args:
            task: The task description or content to process
            
        Returns:
            The agent's response as a string
        """
        print(f"\n{'='*60}")
        print(f"SUB-AGENT {self.agent_id} PROCESSING...")
        print(f"{'='*60}")
        
        try:
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": task}
                ],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            
            result = response.choices[0].message.content
            print(f"Sub-Agent {self.agent_id} completed processing.")
            return result
            
        except Exception as e:
            error_msg = f"Error in Sub-Agent {self.agent_id}: {str(e)}"
            print(error_msg)
            return error_msg

