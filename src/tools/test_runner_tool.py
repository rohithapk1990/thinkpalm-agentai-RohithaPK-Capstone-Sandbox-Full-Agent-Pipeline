"""
TestRunnerTool - Execute pytest tests and capture results
"""
import subprocess
import os
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class TestRunnerTool:
    """Tool for running pytest tests"""
    
    def __init__(self, project_root: str = None):
        """Initialize test runner tool with project root path"""
        if project_root is None:
            # Get the directory containing this file (tools/)
            tools_dir = os.path.dirname(os.path.abspath(__file__))
            # Go up one level to project root
            project_root = os.path.dirname(tools_dir)
        
        self.project_root = project_root
        self.tests_dir = os.path.join(project_root, "tests", "playwright")
        self.reports_dir = os.path.join(project_root, "reports")
        
        # Ensure reports directory exists
        os.makedirs(self.reports_dir, exist_ok=True)
        
        logger.info(f"TestRunnerTool initialized with project root: {project_root}")
    
    def run(self, test_path: str = None, verbose: bool = True, 
            browser: str = None, headed: bool = False) -> Dict[str, Any]:
        """
        Run pytest tests
        
        Args:
            test_path: Specific test file or directory to run (default: all tests)
            verbose: Enable verbose output
            browser: Browser to use (chromium, firefox, webkit)
            headed: Run in headed mode (visible browser)
        
        Returns:
            Dictionary with test execution results
        """
        try:
            # Build pytest command
            cmd = ["python", "-m", "pytest"]
            
            # Determine test path
            if test_path:
                if os.path.isabs(test_path):
                    cmd.append(test_path)
                else:
                    cmd.append(os.path.join(self.tests_dir, test_path))
            else:
                cmd.append(self.tests_dir)
            
            # Add verbose flag
            if verbose:
                cmd.append("-v")
            
            # Add browser option if specified
            if browser:
                cmd.extend(["--browser", browser])
            
            # Add headed mode if specified
            if headed:
                cmd.append("--headed")
            
            # Change to project root directory
            original_dir = os.getcwd()
            os.chdir(self.project_root)
            
            logger.info(f"Running pytest command: {' '.join(cmd)}")
            
            # Run pytest
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            # Restore original directory
            os.chdir(original_dir)
            
            # Parse results
            execution_result = {
                "success": result.returncode == 0,
                "returncode": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "command": " ".join(cmd)
            }
            
            # Parse test statistics from output
            execution_result["stats"] = self._parse_test_stats(result.stdout)
            
            # Parse individual test results
            execution_result["test_results"] = self._parse_test_results(result.stdout, result.stderr)
            
            if result.returncode == 0:
                logger.info("Tests executed successfully")
            else:
                logger.warning(f"Tests failed with return code: {result.returncode}")
            
            return execution_result
            
        except subprocess.TimeoutExpired:
            logger.error("Test execution timed out")
            return {
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": "Test execution timed out after 5 minutes",
                "command": " ".join(cmd),
                "stats": {}
            }
        except Exception as e:
            logger.error(f"Failed to run tests: {str(e)}")
            return {
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": str(e),
                "command": " ".join(cmd) if 'cmd' in locals() else "",
                "stats": {}
            }
    
    def _parse_test_stats(self, output: str) -> Dict[str, Any]:
        """
        Parse test statistics from pytest output
        
        Args:
            output: pytest stdout output
        
        Returns:
            Dictionary with test statistics
        """
        stats = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "errors": 0
        }
        
        try:
            # Look for summary line like "=== 12 passed in 15.23s ==="
            lines = output.split('\n')
            for line in lines:
                if 'passed' in line or 'failed' in line or 'error' in line or 'skipped' in line:
                    # Parse numbers from the line
                    import re
                    numbers = re.findall(r'\d+', line)
                    if numbers:
                        stats["total"] = sum(int(n) for n in numbers)
                        
                        if 'passed' in line:
                            passed_match = re.search(r'(\d+)\s+passed', line)
                            if passed_match:
                                stats["passed"] = int(passed_match.group(1))
                        
                        if 'failed' in line:
                            failed_match = re.search(r'(\d+)\s+failed', line)
                            if failed_match:
                                stats["failed"] = int(failed_match.group(1))
                        
                        if 'error' in line:
                            error_match = re.search(r'(\d+)\s+error', line)
                            if error_match:
                                stats["errors"] = int(error_match.group(1))
                        
                        if 'skipped' in line:
                            skipped_match = re.search(r'(\d+)\s+skipped', line)
                            if skipped_match:
                                stats["skipped"] = int(skipped_match.group(1))
                        break
            
        except Exception as e:
            logger.warning(f"Failed to parse test stats: {str(e)}")
        
        return stats
    
    def _parse_test_results(self, output: str, stderr: str) -> Dict[str, Any]:
        """
        Parse individual test results from pytest output
        
        Args:
            output: pytest stdout output
            stderr: pytest stderr output
        
        Returns:
            Dictionary with test results including passed and failed tests
        """
        results = {
            "passed": [],
            "failed": [],
            "errors": []
        }
        
        try:
            import re
            
            # Parse stdout for test results
            lines = output.split('\n')
            current_test = None
            current_error = []
            
            for line in lines:
                # Match test lines like "tests/playwright/test_login.py::test_successful_login PASSED"
                test_match = re.match(r'(tests/playwright/[^:]+::[^ ]+)\s+(PASSED|FAILED|ERROR)', line)
                if test_match:
                    test_name = test_match.group(1)
                    status = test_match.group(2)
                    
                    # Extract just the test function name for cleaner display
                    clean_name = test_name.split('::')[-1]
                    
                    if status == 'PASSED':
                        results["passed"].append({
                            "name": clean_name,
                            "full_name": test_name
                        })
                    elif status == 'FAILED':
                        current_test = clean_name
                        current_error = []
                    elif status == 'ERROR':
                        current_test = clean_name
                        current_error = []
                
                # Collect error lines after a failed test
                elif current_test and (line.strip().startswith('assert') or 
                                      line.strip().startswith('Error:') or
                                      'AssertionError' in line or
                                      'AssertionError' in line or
                                      line.strip().startswith('E   ')):
                    # Extract the actual error message (first non-empty line)
                    error_line = line.strip()
                    if error_line and not error_line.startswith('E       '):
                        current_error.append(error_line)
                
                # End of error collection
                elif current_test and line.strip() == '':
                    if current_error:
                        # Get the first meaningful error line
                        error_msg = current_error[0] if current_error else "Unknown error"
                        # Clean up error message
                        error_msg = re.sub(r'^E\s+', '', error_msg)
                        error_msg = re.sub(r'^assert\s+', '', error_msg)
                        error_msg = re.sub(r'\s+', ' ', error_msg).strip()
                        
                        results["failed"].append({
                            "name": current_test,
                            "error": error_msg[:100]  # Limit to 100 characters
                        })
                    current_test = None
                    current_error = []
            
            # Parse stderr for additional error information
            if stderr:
                for line in stderr.split('\n'):
                    if 'Error' in line or 'error' in line:
                        results["errors"].append(line.strip())
            
        except Exception as e:
            logger.warning(f"Failed to parse test results: {str(e)}")
        
        return results
    
    def run_specific_test(self, test_file: str, test_function: str = None) -> Dict[str, Any]:
        """
        Run a specific test function
        
        Args:
            test_file: Test file name (e.g., "test_login.py")
            test_function: Specific test function to run (e.g., "test_successful_login")
        
        Returns:
            Dictionary with test execution results
        """
        try:
            test_path = os.path.join(self.tests_dir, test_file)
            
            if test_function:
                test_path = f"{test_path}::{test_function}"
            
            return self.run(test_path=test_path)
            
        except Exception as e:
            logger.error(f"Failed to run specific test: {str(e)}")
            return {
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": str(e),
                "command": "",
                "stats": {}
            }
    
    def get_test_list(self) -> list:
        """
        Get list of all available tests
        
        Returns:
            List of test file names
        """
        try:
            test_files = []
            
            for filename in os.listdir(self.tests_dir):
                if filename.endswith('.py') and filename.startswith('test_'):
                    test_files.append(filename)
            
            logger.info(f"Found {len(test_files)} test files")
            return sorted(test_files)
            
        except Exception as e:
            logger.error(f"Failed to get test list: {str(e)}")
            return []
