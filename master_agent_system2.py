"""
Master/Orchestrator Agent Implementation for System 2
Takes output.txt from System 1 as input and coordinates 3 new sub-agents.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from typing import List, Dict
from sub_agent import SubAgent
from config import (
    MASTER_SYSTEM_2_PROMPT,
    SUB_AGENT_SYSTEM_2_1_PROMPT,
    SUB_AGENT_SYSTEM_2_2_PROMPT,
    SUB_AGENT_SYSTEM_2_3_PROMPT,
    TEMPERATURE,
    MAX_TOKENS,
    OPENAI_MODEL
)

# Load environment variables
load_dotenv()


class MasterAgentSystem2:
    """
    The Master Orchestrator Agent for System 2.
    Takes the output from System 1 and coordinates specialized sub-agents.
    """
    
    def __init__(self):
        """Initialize the master agent and its sub-agents for System 2."""
        self.system_prompt = MASTER_SYSTEM_2_PROMPT
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Initialize sub-agents with System 2 prompts
        self.sub_agents = [
            SubAgent(1, SUB_AGENT_SYSTEM_2_1_PROMPT),  # Action Plans Agent
            SubAgent(2, SUB_AGENT_SYSTEM_2_2_PROMPT),  # Risk Assessment Agent
            SubAgent(3, SUB_AGENT_SYSTEM_2_3_PROMPT)   # Measurement Strategy Agent
        ]
        
        print("System 2 Master Agent initialized with 3 sub-agents.")
        
    def extract_txt_content(self, txt_path: str) -> str:
        """
        Extract text content from a text file.
        
        Args:
            txt_path: Path to the text file (output.txt from System 1)
            
        Returns:
            Text content as a string
        """
        print(f"\n{'='*60}")
        print(f"SYSTEM 2: READING INPUT FILE...")
        print(f"{'='*60}")
        
        try:
            with open(txt_path, 'r', encoding='utf-8') as f:
                text_content = f.read()
                
            print(f"Successfully read {len(text_content)} characters from input file.")
            return text_content
            
        except Exception as e:
            error_msg = f"Error reading text file: {str(e)}"
            print(error_msg)
            return error_msg
    
    def initial_analysis(self, system1_output: str) -> Dict[str, str]:
        """
        Master agent's initial analysis and task delegation for System 2.
        
        Args:
            system1_output: The output from System 1
            
        Returns:
            Dictionary containing tasks for each sub-agent
        """
        print(f"\n{'='*60}")
        print(f"SYSTEM 2 MASTER AGENT: INITIAL ANALYSIS")
        print(f"{'='*60}")
        
        prompt = f"""
Based on the following analysis from System 1, extract and organize information 
for three specialized sub-agents:

1. Extract content for the Action Plans Agent (goals and recommendations needing specific actions)
2. Extract content for the Risk Assessment Agent (challenges, patterns, and potential obstacles)
3. Extract content for the Measurement Strategy Agent (tracking frameworks and metrics)

SYSTEM 1 OUTPUT:
{system1_output}

Please structure your response as follows:
TASK_1: [content for Action Plans Agent]
TASK_2: [content for Risk Assessment Agent]
TASK_3: [content for Measurement Strategy Agent]
"""
        
        try:
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            
            result = response.choices[0].message.content
            print("System 2 Master Agent completed initial analysis.")
            
            # Parse the tasks
            tasks = self._parse_tasks(result)
            return tasks
            
        except Exception as e:
            error_msg = f"Error in System 2 Master Agent initial analysis: {str(e)}"
            print(error_msg)
            return {"error": error_msg}
    
    def _parse_tasks(self, response: str) -> Dict[str, str]:
        """
        Parse the master agent's response to extract individual tasks.
        
        Args:
            response: The master agent's response containing tasks
            
        Returns:
            Dictionary mapping task IDs to task descriptions
        """
        tasks = {}
        lines = response.split('\n')
        
        current_task = None
        task_content = []
        
        for line in lines:
            if line.strip().startswith('TASK_1:'):
                if current_task:
                    tasks[current_task] = '\n'.join(task_content)
                current_task = 'task_1'
                task_content = [line.replace('TASK_1:', '').strip()]
            elif line.strip().startswith('TASK_2:'):
                if current_task:
                    tasks[current_task] = '\n'.join(task_content)
                current_task = 'task_2'
                task_content = [line.replace('TASK_2:', '').strip()]
            elif line.strip().startswith('TASK_3:'):
                if current_task:
                    tasks[current_task] = '\n'.join(task_content)
                current_task = 'task_3'
                task_content = [line.replace('TASK_3:', '').strip()]
            elif current_task and line.strip():
                task_content.append(line.strip())
        
        # Add the last task
        if current_task:
            tasks[current_task] = '\n'.join(task_content)
        
        # If parsing fails, use the full response for all tasks
        if not tasks:
            tasks = {
                'task_1': response,
                'task_2': response,
                'task_3': response
            }
            
        return tasks
    
    def coordinate_sub_agents(self, tasks: Dict[str, str]) -> List[str]:
        """
        Distribute tasks to sub-agents and collect their outputs.
        
        Args:
            tasks: Dictionary of tasks for each sub-agent
            
        Returns:
            List of outputs from each sub-agent
        """
        print(f"\n{'='*60}")
        print(f"SYSTEM 2: COORDINATING SUB-AGENTS...")
        print(f"{'='*60}")
        
        outputs = []
        task_keys = ['task_1', 'task_2', 'task_3']
        
        for i, (sub_agent, task_key) in enumerate(zip(self.sub_agents, task_keys), 1):
            task = tasks.get(task_key, "Analyze the provided content.")
            output = sub_agent.process(task)
            outputs.append(output)
            
        return outputs
    
    def final_synthesis(self, system1_output: str, sub_agent_outputs: List[str]) -> str:
        """
        Master agent's final synthesis of all sub-agent outputs for System 2.
        
        Args:
            system1_output: The original System 1 output
            sub_agent_outputs: List of outputs from all System 2 sub-agents
            
        Returns:
            Final synthesized output
        """
        print(f"\n{'='*60}")
        print(f"SYSTEM 2 MASTER AGENT: FINAL SYNTHESIS")
        print(f"{'='*60}")
        
        prompt = f"""
You have received outputs from your three specialized sub-agents after they 
analyzed the System 1 output. Now synthesize their insights into a comprehensive 
implementation guide.

ORIGINAL SYSTEM 1 OUTPUT (Summary):
{system1_output[:1500]}... [truncated]

SUB-AGENT 1 OUTPUT (Action Plans Agent):
{sub_agent_outputs[0]}

SUB-AGENT 2 OUTPUT (Risk Assessment Agent):
{sub_agent_outputs[1]}

SUB-AGENT 3 OUTPUT (Measurement Strategy Agent):
{sub_agent_outputs[2]}

Create a comprehensive implementation guide that integrates all three perspectives 
into a cohesive, actionable plan. Follow the output format specified in your system prompt.
"""
        
        try:
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            
            result = response.choices[0].message.content
            print("System 2 Master Agent completed final synthesis.")
            return result
            
        except Exception as e:
            error_msg = f"Error in System 2 Master Agent final synthesis: {str(e)}"
            print(error_msg)
            return error_msg
    
    def orchestrate(self, input_txt_path: str) -> str:
        """
        Main orchestration method for System 2.
        
        Args:
            input_txt_path: Path to the text file (output.txt from System 1)
            
        Returns:
            Final output from System 2 master agent
        """
        print(f"\n{'#'*60}")
        print(f"# STARTING SYSTEM 2 MULTI-AGENT ORCHESTRATION")
        print(f"{'#'*60}\n")
        
        # Step 1: Read System 1 output
        system1_output = self.extract_txt_content(input_txt_path)
        
        if system1_output.startswith("Error"):
            return system1_output
        
        # Step 2: Master agent analyzes and creates tasks
        tasks = self.initial_analysis(system1_output)
        
        if "error" in tasks:
            return tasks["error"]
        
        # Step 3: Sub-agents process their tasks
        sub_agent_outputs = self.coordinate_sub_agents(tasks)
        
        # Step 4: Master agent synthesizes final output
        final_output = self.final_synthesis(system1_output, sub_agent_outputs)
        
        print(f"\n{'#'*60}")
        print(f"# SYSTEM 2 ORCHESTRATION COMPLETE")
        print(f"{'#'*60}\n")
        
        return final_output

