"""
CLI Interface for the Agentic QA Automation Pipeline
Provides command-line interface for running the test generation and execution pipeline
"""
import sys
import os
import argparse
import logging

# Add project root to path for imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from orchestrator.pipeline import PipelineOrchestrator
from tools.memory_tool import MemoryTool
from tools.file_tool import FileTool
from tools.jira_tool import JiraTool

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CLI:
    """Command-line interface for the agentic QA pipeline"""
    
    def __init__(self):
        """Initialize CLI"""
        self.orchestrator = PipelineOrchestrator()
        self.memory_tool = MemoryTool()
        self.file_tool = FileTool()
    
    def run(self, args):
        """Run CLI with provided arguments"""
        if args.command == "generate":
            self.generate_pipeline(args)
        elif args.command == "run":
            self.run_tests(args)
        elif args.command == "history":
            self.show_history(args)
        elif args.command == "memory":
            self.show_memory(args)
        elif args.command == "clear":
            self.clear_memory(args)
        else:
            self.print_help()
    
    def generate_pipeline(self, args):
        """
        Run the complete generation pipeline
        
        Args:
            args: Command-line arguments
        """
        print("\n" + "="*60)
        print("AGENTIC QA AUTOMATION PIPELINE")
        print("="*60)
        print(f"Feature: {args.feature}")
        print("="*60 + "\n")
        
        # Run pipeline
        results = self.orchestrator.run_pipeline(
            feature_description=args.feature,
            run_tests=not args.no_run,
            save_files=not args.no_save,
            feature_filename=args.feature_file,
            script_filename=args.script_file
        )
        
        # Print results
        self.orchestrator.print_results(results)
        
        # Save detailed output if requested
        if args.output:
            self.save_output(results, args.output)
    
    def run_tests(self, args):
        """
        Run existing tests
        
        Args:
            args: Command-line arguments
        """
        print("\n" + "="*60)
        print("RUNNING TESTS")
        print("="*60)
        
        from tools.test_runner_tool import TestRunnerTool
        
        test_runner = TestRunnerTool()
        
        if args.test_file:
            print(f"Running: {args.test_file}")
            results = test_runner.run(args.test_file, verbose=True)
        else:
            print("Running all tests")
            results = test_runner.run(verbose=True)
        
        print("\n" + "="*60)
        print("TEST RESULTS")
        print("="*60)
        print(f"Status: {'✓ PASSED' if results['success'] else '✗ FAILED'}")
        
        stats = results.get('stats', {})
        parsed_results = results.get('test_results', {})
        
        print(f"\nTest Summary:")
        print(f"Total:  {stats.get('total', 0)}")
        print(f"Passed: {stats.get('passed', 0)}")
        print(f"Failed: {stats.get('failed', 0)}")
        print(f"Skipped: {stats.get('skipped', 0)}")
        
        # Display failed tests with simplified error messages
        failed_tests = parsed_results.get('failed', [])
        if failed_tests:
            print(f"\nFailed Tests:")
            for test in failed_tests:
                print(f"  ✖ {test['name']} → {test['error']}")
        
        # Display passed tests (summary)
        passed_tests = parsed_results.get('passed', [])
        if passed_tests:
            print(f"\nPassed Tests: {len(passed_tests)}")
        
        print("="*60 + "\n")
        
        # Show technical details only if failed and stderr exists
        if not results['success'] and results.get('stderr'):
            print("ERROR LOGS (Technical Details):")
            print(results['stderr'])
    
    def show_history(self, args):
        """
        Show execution history from memory
        
        Args:
            args: Command-line arguments
        """
        print("\n" + "="*60)
        print("EXECUTION HISTORY")
        print("="*60)
        
        if args.latest:
            # Show latest run
            latest = self.memory_tool.retrieve_latest()
            if latest:
                self.print_run_details(latest)
            else:
                print("No runs found in memory.")
        else:
            # Show all runs
            runs = self.memory_tool.retrieve_all()
            if runs:
                print(f"Total runs: {len(runs)}\n")
                for run in runs:
                    print(f"Run ID: {run['run_id']}")
                    print(f"Feature: {run['feature']}")
                    print(f"Timestamp: {run['timestamp']}")
                    print(f"Execution Result: {run.get('execution_result', 'Not executed')}")
                    print("-"*60)
            else:
                print("No runs found in memory.")
        
        print("="*60 + "\n")
    
    def show_memory(self, args):
        """
        Show memory statistics
        
        Args:
            args: Command-line arguments
        """
        print("\n" + "="*60)
        print("MEMORY STATISTICS")
        print("="*60)
        
        stats = self.memory_tool.get_memory_stats()
        
        print(f"Total Runs: {stats.get('total_runs', 0)}")
        print(f"Last Updated: {stats.get('last_updated', 'N/A')}")
        print(f"Runs with Execution: {stats.get('runs_with_execution', 0)}")
        print(f"Runs with Coverage: {stats.get('runs_with_coverage', 0)}")
        print("="*60 + "\n")
    
    def clear_memory(self, args):
        """
        Clear memory
        
        Args:
            args: Command-line arguments
        """
        print("\n" + "="*60)
        print("CLEARING MEMORY")
        print("="*60)
        
        if args.confirm:
            self.memory_tool.clear_memory()
            print("Memory cleared successfully.")
        else:
            print("Please use --confirm flag to clear memory.")
            print("Example: python main.py clear --confirm")
        
        print("="*60 + "\n")
    
    def print_run_details(self, run: dict):
        """Print details of a specific run"""
        print(f"\nRun ID: {run['run_id']}")
        print(f"Timestamp: {run['timestamp']}")
        print(f"Feature: {run['feature']}")
        print("-"*60)
        print("\nGENERATED TEST CASES:")
        print(run.get('test_cases', 'N/A')[:500] + "..." if len(run.get('test_cases', '')) > 500 else run.get('test_cases', 'N/A'))
        print("\nGENERATED SCRIPTS:")
        print(run.get('scripts', 'N/A')[:500] + "..." if len(run.get('scripts', '')) > 500 else run.get('scripts', 'N/A'))
        print("\nEXECUTION RESULT:")
        print(run.get('execution_result', 'Not executed'))
        print("\nCOVERAGE ANALYSIS:")
        print(run.get('coverage_analysis', 'No analysis')[:500] + "..." if len(run.get('coverage_analysis', '')) > 500 else run.get('coverage_analysis', 'No analysis'))
        print("-"*60)
    
    def save_output(self, results: dict, output_file: str):
        """Save pipeline output to file"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("PIPELINE EXECUTION RESULTS\n")
                f.write("="*60 + "\n")
                f.write(f"Feature: {results['feature']}\n")
                f.write(f"Status: {'SUCCESS' if results['success'] else 'FAILED'}\n")
                f.write(f"Run ID: {results.get('run_id', 'N/A')}\n")
                f.write("="*60 + "\n\n")
                
                for step in results['steps']:
                    f.write(f"Step: {step['step']}\n")
                    f.write(f"Success: {step['success']}\n")
                    if not step['success']:
                        f.write(f"Error: {step.get('error', 'Unknown')}\n")
                    f.write("-"*40 + "\n")
                
                # Add coverage analysis
                for step in results['steps']:
                    if step['step'] == 'analyze_coverage' and step.get('success'):
                        f.write("\nCOVERAGE ANALYSIS:\n")
                        f.write(step.get('coverage_analysis', 'No analysis'))
                        f.write("\n")
            
            print(f"\nOutput saved to: {output_file}")
            
        except Exception as e:
            logger.error(f"Failed to save output: {str(e)}")
    
    def print_help(self):
        """Print help information"""
        print("\n" + "="*60)
        print("AGENTIC QA AUTOMATION PIPELINE - CLI")
        print("="*60 + "\n")
        print("Usage: python main.py <command> [options]\n")
        print("Commands:")
        print("  generate    Generate test cases and scripts for a feature")
        print("  run         Run existing tests")
        print("  history     Show execution history")
        print("  memory      Show memory statistics")
        print("  clear       Clear memory")
        print("\nUse 'python main.py <command> --help' for command-specific help")
        print("="*60 + "\n")


def main():
    """Main entry point for CLI"""
    parser = argparse.ArgumentParser(
        description="Agentic QA Automation Pipeline CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate test cases and scripts')
    generate_parser.add_argument('feature', help='Feature description to generate tests for')
    generate_parser.add_argument('--no-run', action='store_true', help='Skip test execution')
    generate_parser.add_argument('--no-save', action='store_true', help='Skip saving files')
    generate_parser.add_argument('--feature-file', help='Custom feature filename')
    generate_parser.add_argument('--script-file', help='Custom script filename')
    generate_parser.add_argument('--output', help='Save output to file')
    
    # Run command
    run_parser = subparsers.add_parser('run', help='Run existing tests')
    run_parser.add_argument('--test-file', help='Specific test file to run')
    
    # History command
    history_parser = subparsers.add_parser('history', help='Show execution history')
    history_parser.add_argument('--latest', action='store_true', help='Show only latest run')
    
    # Memory command
    memory_parser = subparsers.add_parser('memory', help='Show memory statistics')
    
    # Clear command
    clear_parser = subparsers.add_parser('clear', help='Clear memory')
    clear_parser.add_argument('--confirm', action='store_true', help='Confirm memory clear')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    cli = CLI()
    cli.run(args)


if __name__ == "__main__":
    main()
