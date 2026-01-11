"""
Master/Orchestrator Agent Implementation
Coordinates the workflow between PDF processing and sub-agents.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from typing import List, Dict
from pypdf import PdfReader
from sub_agent import SubAgent
from config import (
    MASTER_SYSTEM_PROMPT,
    SUB_AGENT_1_SYSTEM_PROMPT,
    SUB_AGENT_2_SYSTEM_PROMPT,
    SUB_AGENT_3_SYSTEM_PROMPT,
    TEMPERATURE,
    MAX_TOKENS,
    OPENAI_MODEL
)

# Load environment variables
load_dotenv()


class MasterAgent:
    """
    The Master Orchestrator Agent that coordinates the entire workflow.
    """
    
    def __init__(self):
        """Initialize the master agent and its sub-agents."""
        self.system_prompt = MASTER_SYSTEM_PROMPT
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Initialize sub-agents with their respective system prompts
        self.sub_agents = [
            SubAgent(1, SUB_AGENT_1_SYSTEM_PROMPT),
            SubAgent(2, SUB_AGENT_2_SYSTEM_PROMPT),
            SubAgent(3, SUB_AGENT_3_SYSTEM_PROMPT)
        ]
        
        print("Master Agent initialized with 3 sub-agents.")
        
    def extract_pdf_content(self, pdf_path: str) -> str:
        """
        Extract text content from a PDF file.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Extracted text content as a string
        """
        print(f"\n{'='*60}")
        print(f"EXTRACTING PDF CONTENT...")
        print(f"{'='*60}")
        
        try:
            reader = PdfReader(pdf_path)
            text_content = ""
            
            for page_num, page in enumerate(reader.pages, 1):
                text_content += f"\n--- Page {page_num} ---\n"
                text_content += page.extract_text()
                
            print(f"Successfully extracted {len(reader.pages)} pages from PDF.")
            return text_content
            
        except Exception as e:
            error_msg = f"Error extracting PDF: {str(e)}"
            print(error_msg)
            return error_msg
    
    def initial_analysis(self, pdf_content: str) -> Dict[str, str]:
        """
        Master agent's initial analysis and task delegation.
        
        Args:
            pdf_content: The extracted PDF content
            
        Returns:
            Dictionary containing tasks for each sub-agent
        """
        print(f"\n{'='*60}")
        print(f"MASTER AGENT: INITIAL ANALYSIS")
        print(f"{'='*60}")
        
        prompt = f"""
Based on the following PDF content, analyze it and create three specific tasks 
to delegate to your sub-agents:

1. A task for the Analytical Agent (focuses on data analysis and patterns)
2. A task for the Critical Thinking Agent (focuses on evaluation and critique)
3. A task for the Creative Solutions Agent (focuses on innovation and possibilities)

PDF CONTENT:
{pdf_content}

Please structure your response as follows:
TASK_1: [task for analytical agent]
TASK_2: [task for critical thinking agent]
TASK_3: [task for creative solutions agent]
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
            print("Master Agent completed initial analysis.")
            
            # Parse the tasks
            tasks = self._parse_tasks(result)
            return tasks
            
        except Exception as e:
            error_msg = f"Error in Master Agent initial analysis: {str(e)}"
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
        
        for line in lines:
            if line.strip().startswith('TASK_1:'):
                tasks['task_1'] = line.replace('TASK_1:', '').strip()
            elif line.strip().startswith('TASK_2:'):
                tasks['task_2'] = line.replace('TASK_2:', '').strip()
            elif line.strip().startswith('TASK_3:'):
                tasks['task_3'] = line.replace('TASK_3:', '').strip()
        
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
        print(f"COORDINATING SUB-AGENTS...")
        print(f"{'='*60}")
        
        outputs = []
        task_keys = ['task_1', 'task_2', 'task_3']
        
        for i, (sub_agent, task_key) in enumerate(zip(self.sub_agents, task_keys), 1):
            task = tasks.get(task_key, "Analyze the provided content.")
            output = sub_agent.process(task)
            outputs.append(output)
            
        return outputs
    
    def final_synthesis(self, pdf_content: str, sub_agent_outputs: List[str]) -> str:
        """
        Master agent's final synthesis of all sub-agent outputs.
        
        Args:
            pdf_content: The original PDF content
            sub_agent_outputs: List of outputs from all sub-agents
            
        Returns:
            Final synthesized output
        """
        print(f"\n{'='*60}")
        print(f"MASTER AGENT: FINAL SYNTHESIS")
        print(f"{'='*60}")
        
        prompt = f"""
You have received outputs from your three specialized sub-agents after they 
analyzed the PDF content. Now synthesize their insights into a comprehensive 
final output.

ORIGINAL PDF CONTENT (Summary):
{pdf_content[:1000]}... [truncated]

SUB-AGENT 1 OUTPUT (Analytical Agent):
{sub_agent_outputs[0]}

SUB-AGENT 2 OUTPUT (Critical Thinking Agent):
{sub_agent_outputs[1]}

SUB-AGENT 3 OUTPUT (Creative Solutions Agent):
{sub_agent_outputs[2]}

Based on all of the above, provide a comprehensive final analysis that 
incorporates insights from all perspectives.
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
            print("Master Agent completed final synthesis.")
            return result
            
        except Exception as e:
            error_msg = f"Error in Master Agent final synthesis: {str(e)}"
            print(error_msg)
            return error_msg
    
    def orchestrate(self, pdf_path: str) -> str:
        """
        Main orchestration method that coordinates the entire workflow.
        
        Args:
            pdf_path: Path to the PDF file to process
            
        Returns:
            Final output from the master agent
        """
        print(f"\n{'#'*60}")
        print(f"# STARTING MULTI-AGENT ORCHESTRATION")
        print(f"{'#'*60}\n")
        
        # Step 1: Extract PDF content
        pdf_content = self.extract_pdf_content(pdf_path)
        
        if pdf_content.startswith("Error"):
            return pdf_content
        
        # Step 2: Master agent analyzes and creates tasks
        tasks = self.initial_analysis(pdf_content)
        
        if "error" in tasks:
            return tasks["error"]
        
        # Step 3: Sub-agents process their tasks
        sub_agent_outputs = self.coordinate_sub_agents(tasks)
        
        # Step 4: Master agent synthesizes final output
        final_output = self.final_synthesis(pdf_content, sub_agent_outputs)
        
        print(f"\n{'#'*60}")
        print(f"# ORCHESTRATION COMPLETE")
        print(f"{'#'*60}\n")
        
        return final_output

