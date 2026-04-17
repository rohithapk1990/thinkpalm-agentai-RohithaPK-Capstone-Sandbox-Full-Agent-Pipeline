"""
Main Entry Point for Agentic QA Automation Pipeline
This is the primary entry point for running the complete AI-powered test automation system
"""
import sys
import os

# Add src directory to path for imports
project_root = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(project_root, "src")
sys.path.insert(0, src_path)

from ui.cli import main as cli_main

if __name__ == "__main__":
    cli_main()
