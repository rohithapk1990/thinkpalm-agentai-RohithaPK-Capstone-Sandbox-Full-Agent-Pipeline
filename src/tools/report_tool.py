"""
ReportTool - Generate test reports (Allure, HTML, etc.)
"""
import subprocess
import os
import logging
from typing import Dict, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class ReportTool:
    """Tool for generating test reports"""
    
    def __init__(self, project_root: str = None):
        """Initialize report tool with project root path"""
        if project_root is None:
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        self.project_root = project_root
        self.reports_dir = os.path.join(project_root, "reports")
        self.allure_results_dir = os.path.join(self.reports_dir, "allure-results")
        self.allure_report_dir = os.path.join(self.reports_dir, "allure-report")
        
        # Ensure directories exist
        os.makedirs(self.reports_dir, exist_ok=True)
        os.makedirs(self.allure_results_dir, exist_ok=True)
        
        logger.info(f"ReportTool initialized with project root: {project_root}")
    
    def generate_allure_report(self, test_results: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Generate Allure report from test results
        
        Args:
            test_results: Test execution results from TestRunnerTool
        
        Returns:
            Dictionary with report generation results
        """
        try:
            # Generate HTML report
            cmd = ["allure", "generate", self.allure_results_dir, "-o", self.allure_report_dir, "--clean"]
            
            original_dir = os.getcwd()
            os.chdir(self.project_root)
            
            logger.info(f"Running allure command: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            os.chdir(original_dir)
            
            report_result = {
                "success": result.returncode == 0,
                "report_path": self.allure_report_dir,
                "stdout": result.stdout,
                "stderr": result.stderr
            }
            
            if result.returncode == 0:
                logger.info(f"Allure report generated at: {self.allure_report_dir}")
            else:
                logger.warning(f"Allure report generation failed: {result.stderr}")
            
            return report_result
            
        except subprocess.TimeoutExpired:
            logger.error("Allure report generation timed out")
            return {
                "success": False,
                "report_path": self.allure_report_dir,
                "stdout": "",
                "stderr": "Report generation timed out"
            }
        except Exception as e:
            logger.error(f"Failed to generate Allure report: {str(e)}")
            return {
                "success": False,
                "report_path": self.allure_report_dir,
                "stdout": "",
                "stderr": str(e)
            }
    
    def generate_html_summary(self, test_results: Dict[str, Any], feature: str = None) -> str:
        """
        Generate HTML summary report
        
        Args:
            test_results: Test execution results
            feature: Feature description
        
        Returns:
            HTML content for the report
        """
        try:
            stats = test_results.get("stats", {})
            
            html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Test Execution Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 2px solid #007bff; padding-bottom: 10px; }}
        .summary {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; margin: 20px 0; }}
        .stat-card {{ background: #f8f9fa; padding: 15px; border-radius: 6px; text-align: center; }}
        .stat-value {{ font-size: 2em; font-weight: bold; }}
        .stat-label {{ color: #666; font-size: 0.9em; }}
        .passed {{ color: #28a745; }}
        .failed {{ color: #dc3545; }}
        .section {{ margin: 20px 0; }}
        .section h2 {{ color: #007bff; }}
        pre {{ background: #f8f9fa; padding: 15px; border-radius: 6px; overflow-x: auto; }}
        .timestamp {{ color: #666; font-size: 0.9em; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Test Execution Report</h1>
        <p class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        
        {f'<p><strong>Feature:</strong> {feature}</p>' if feature else ''}
        
        <div class="summary">
            <div class="stat-card">
                <div class="stat-value {('passed' if stats.get('total', 0) == stats.get('passed', 0) else 'failed')}">{stats.get('total', 0)}</div>
                <div class="stat-label">Total Tests</div>
            </div>
            <div class="stat-card">
                <div class="stat-value passed">{stats.get('passed', 0)}</div>
                <div class="stat-label">Passed</div>
            </div>
            <div class="stat-card">
                <div class="stat-value failed">{stats.get('failed', 0)}</div>
                <div class="stat-label">Failed</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{stats.get('skipped', 0)}</div>
                <div class="stat-label">Skipped</div>
            </div>
        </div>
        
        <div class="section">
            <h2>Execution Status</h2>
            <p><strong>Result:</strong> {'✓ PASSED' if test_results.get('success') else '✗ FAILED'}</p>
        </div>
        
        <div class="section">
            <h2>Command</h2>
            <pre>{test_results.get('command', 'N/A')}</pre>
        </div>
        
        {f'<div class="section"><h2>Output</h2><pre>{test_results.get("stdout", "")}</pre></div>' if test_results.get('stdout') else ''}
        
        {f'<div class="section"><h2>Errors</h2><pre>{test_results.get("stderr", "")}</pre></div>' if test_results.get('stderr') else ''}
    </div>
</body>
</html>
            """
            
            # Save HTML report
            report_path = os.path.join(self.reports_dir, "test_report.html")
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logger.info(f"HTML report saved to: {report_path}")
            return report_path
            
        except Exception as e:
            logger.error(f"Failed to generate HTML summary: {str(e)}")
            return None
    
    def generate_text_summary(self, test_results: Dict[str, Any], feature: str = None) -> str:
        """
        Generate text summary report
        
        Args:
            test_results: Test execution results
            feature: Feature description
        
        Returns:
            Text summary
        """
        try:
            stats = test_results.get("stats", {})
            
            summary = f"""
{'='*60}
TEST EXECUTION REPORT
{'='*60}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{f'Feature: {feature}' if feature else ''}
{'='*60}

TEST STATISTICS:
  Total Tests:  {stats.get('total', 0)}
  Passed:       {stats.get('passed', 0)}
  Failed:       {stats.get('failed', 0)}
  Skipped:      {stats.get('skipped', 0)}

EXECUTION STATUS:
  Result: {'✓ PASSED' if test_results.get('success') else '✗ FAILED'}

COMMAND:
  {test_results.get('command', 'N/A')}

{'='*60}
"""
            
            if test_results.get('stdout'):
                summary += f"\nOUTPUT:\n{test_results.get('stdout')}\n"
            
            if test_results.get('stderr'):
                summary += f"\nERRORS:\n{test_results.get('stderr')}\n"
            
            summary += f"{'='*60}\n"
            
            return summary
            
        except Exception as e:
            logger.error(f"Failed to generate text summary: {str(e)}")
            return f"Error generating summary: {str(e)}"
    
    def open_report(self, report_type: str = "html") -> bool:
        """
        Open report in default browser
        
        Args:
            report_type: Type of report to open (html or allure)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if report_type == "html":
                report_path = os.path.join(self.reports_dir, "test_report.html")
            elif report_type == "allure":
                report_path = os.path.join(self.allure_report_dir, "index.html")
            else:
                logger.error(f"Unknown report type: {report_type}")
                return False
            
            if not os.path.exists(report_path):
                logger.error(f"Report not found: {report_path}")
                return False
            
            # Open in default browser
            import webbrowser
            webbrowser.open(f"file:///{report_path.replace(os.sep, '/')}")
            
            logger.info(f"Opened report: {report_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to open report: {str(e)}")
            return False
