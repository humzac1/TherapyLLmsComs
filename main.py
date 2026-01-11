"""
Main Execution Script for Dual Multi-Agent Orchestration System

SYSTEM 1: Processes PDF documents → outputs to output.txt
SYSTEM 2: Processes output.txt → outputs to output_system2.txt
"""

from master_agent import MasterAgent
from master_agent_system2 import MasterAgentSystem2


def main():
    """
    Main function to execute both multi-agent systems.
    """
    
    # =========================================================================
    # CONFIGURATION
    # =========================================================================
    
    # System 1: PDF Input Path
    PDF_PATH = ""
    
    # System 1: Output file name
    SYSTEM1_OUTPUT_FILE = "output.txt"
    
    # System 2: Input file (uses System 1 output)
    SYSTEM2_INPUT_FILE = "output.txt"
    
    # System 2: Output file name
    SYSTEM2_OUTPUT_FILE = "output_system2.txt"
    
    # Control which systems to run
    RUN_SYSTEM_1 = True   # Set to False to skip System 1 (if output.txt already exists)
    RUN_SYSTEM_2 = True   # Set to False to run only System 1
    
    # =========================================================================
    # SYSTEM 1: PDF ANALYSIS
    # =========================================================================
    
    if RUN_SYSTEM_1:
        print("\n" + "█"*60)
        print("█" + " "*58 + "█")
        print("█" + "  SYSTEM 1: THERAPY SESSION ANALYSIS  ".center(58) + "█")
        print("█" + " "*58 + "█")
        print("█"*60 + "\n")
        
        # Initialize System 1 master agent
        master1 = MasterAgent()
        
        # Run System 1 orchestration
        system1_output = master1.orchestrate(PDF_PATH)
        
        # Display System 1 output
        print("\n" + "="*60)
        print("SYSTEM 1: FINAL OUTPUT")
        print("="*60)
        print(system1_output)
        print("="*60 + "\n")
        
        # Save System 1 output
        with open(SYSTEM1_OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 1: THERAPY SESSION ANALYSIS\n")
            f.write("="*60 + "\n\n")
            f.write(system1_output)
        print(f"✓ System 1 output saved to: {SYSTEM1_OUTPUT_FILE}\n")
    else:
        print(f"\n⊗ System 1 skipped (using existing {SYSTEM1_OUTPUT_FILE})\n")
    
    # =========================================================================
    # SYSTEM 2: IMPLEMENTATION STRATEGY
    # =========================================================================
    
    if RUN_SYSTEM_2:
        print("\n" + "█"*60)
        print("█" + " "*58 + "█")
        print("█" + "  SYSTEM 2: IMPLEMENTATION STRATEGY  ".center(58) + "█")
        print("█" + " "*58 + "█")
        print("█"*60 + "\n")
        
        # Initialize System 2 master agent
        master2 = MasterAgentSystem2()
        
        # Run System 2 orchestration
        system2_output = master2.orchestrate(SYSTEM2_INPUT_FILE)
        
        # Display System 2 output
        print("\n" + "="*60)
        print("SYSTEM 2: FINAL OUTPUT")
        print("="*60)
        print(system2_output)
        print("="*60 + "\n")
        
        # Save System 2 output
        with open(SYSTEM2_OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("SYSTEM 2: IMPLEMENTATION STRATEGY\n")
            f.write("="*60 + "\n\n")
            f.write(system2_output)
        print(f"✓ System 2 output saved to: {SYSTEM2_OUTPUT_FILE}\n")
    else:
        print("\n⊗ System 2 skipped\n")
    
    # =========================================================================
    # COMPLETION SUMMARY
    # =========================================================================
    
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█" + "  EXECUTION COMPLETE  ".center(58) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    if RUN_SYSTEM_1 and RUN_SYSTEM_2:
        print(f"\n✓ Both systems completed successfully!")
        print(f"  → System 1 output: {SYSTEM1_OUTPUT_FILE}")
        print(f"  → System 2 output: {SYSTEM2_OUTPUT_FILE}\n")
    elif RUN_SYSTEM_1:
        print(f"\n✓ System 1 completed successfully!")
        print(f"  → Output: {SYSTEM1_OUTPUT_FILE}\n")
    elif RUN_SYSTEM_2:
        print(f"\n✓ System 2 completed successfully!")
        print(f"  → Output: {SYSTEM2_OUTPUT_FILE}\n")


if __name__ == "__main__":
    main()

