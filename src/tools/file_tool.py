"""
FileTool - Handle file operations for test automation pipeline
Saves feature files, test scripts, and other artifacts
"""
import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class FileTool:
    """Tool for file operations in test automation pipeline"""
    
    def __init__(self, project_root: str = None):
        """Initialize file tool with project root path"""
        if project_root is None:
            # Get the directory containing this file (tools/)
            tools_dir = os.path.dirname(os.path.abspath(__file__))
            # Go up one level to project root
            project_root = os.path.dirname(tools_dir)
        
        self.project_root = project_root
        self.features_dir = os.path.join(project_root, "features")
        self.tests_dir = os.path.join(project_root, "tests", "playwright")
        
        # Ensure directories exist
        os.makedirs(self.features_dir, exist_ok=True)
        os.makedirs(self.tests_dir, exist_ok=True)
        
        logger.info(f"FileTool initialized with project root: {project_root}")
    
    def save_feature_file(self, filename: str, content: str) -> str:
        """
        Save Gherkin feature file to features directory
        
        Args:
            filename: Name of the feature file (e.g., "login.feature")
            content: Gherkin feature content
        
        Returns:
            Full path to saved file
        """
        try:
            # Ensure .feature extension
            if not filename.endswith('.feature'):
                filename += '.feature'
            
            filepath = os.path.join(self.features_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Feature file saved to: {filepath}")
            return filepath
            
        except Exception as e:
            logger.error(f"Failed to save feature file: {str(e)}")
            raise
    
    def save_test_script(self, filename: str, content: str) -> str:
        """
        Save Playwright test script to tests/playwright directory
        
        Args:
            filename: Name of the test script (e.g., "test_login.py")
            content: Python test script content
        
        Returns:
            Full path to saved file
        """
        try:
            # Ensure .py extension
            if not filename.endswith('.py'):
                filename += '.py'
            
            filepath = os.path.join(self.tests_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Test script saved to: {filepath}")
            return filepath
            
        except Exception as e:
            logger.error(f"Failed to save test script: {str(e)}")
            raise
    
    def read_feature_file(self, filename: str) -> Optional[str]:
        """
        Read Gherkin feature file from features directory
        
        Args:
            filename: Name of the feature file (e.g., "login.feature")
        
        Returns:
            File content or None if not found
        """
        try:
            # Ensure .feature extension
            if not filename.endswith('.feature'):
                filename += '.feature'
            
            filepath = os.path.join(self.features_dir, filename)
            
            if not os.path.exists(filepath):
                logger.warning(f"Feature file not found: {filepath}")
                return None
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            logger.info(f"Feature file read from: {filepath}")
            return content
            
        except Exception as e:
            logger.error(f"Failed to read feature file: {str(e)}")
            return None
    
    def read_test_script(self, filename: str) -> Optional[str]:
        """
        Read Playwright test script from tests/playwright directory
        
        Args:
            filename: Name of the test script (e.g., "test_login.py")
        
        Returns:
            File content or None if not found
        """
        try:
            # Ensure .py extension
            if not filename.endswith('.py'):
                filename += '.py'
            
            filepath = os.path.join(self.tests_dir, filename)
            
            if not os.path.exists(filepath):
                logger.warning(f"Test script not found: {filepath}")
                return None
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            logger.info(f"Test script read from: {filepath}")
            return content
            
        except Exception as e:
            logger.error(f"Failed to read test script: {str(e)}")
            return None
    
    def list_feature_files(self) -> list:
        """
        List all feature files in features directory
        
        Returns:
            List of feature file names
        """
        try:
            feature_files = []
            
            for filename in os.listdir(self.features_dir):
                if filename.endswith('.feature'):
                    feature_files.append(filename)
            
            logger.info(f"Found {len(feature_files)} feature files")
            return sorted(feature_files)
            
        except Exception as e:
            logger.error(f"Failed to list feature files: {str(e)}")
            return []
    
    def list_test_scripts(self) -> list:
        """
        List all test scripts in tests/playwright directory
        
        Returns:
            List of test script names
        """
        try:
            test_scripts = []
            
            for filename in os.listdir(self.tests_dir):
                if filename.endswith('.py') and filename.startswith('test_'):
                    test_scripts.append(filename)
            
            logger.info(f"Found {len(test_scripts)} test scripts")
            return sorted(test_scripts)
            
        except Exception as e:
            logger.error(f"Failed to list test scripts: {str(e)}")
            return []
    
    def delete_file(self, filepath: str) -> bool:
        """
        Delete a file
        
        Args:
            filepath: Full path to file to delete
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                logger.info(f"File deleted: {filepath}")
                return True
            else:
                logger.warning(f"File not found for deletion: {filepath}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to delete file: {str(e)}")
            return False
    
    def file_exists(self, filepath: str) -> bool:
        """
        Check if a file exists
        
        Args:
            filepath: Full path to file
        
        Returns:
            True if file exists, False otherwise
        """
        return os.path.exists(filepath)
    
    def get_project_structure(self) -> dict:
        """
        Get overview of project structure
        
        Returns:
            Dictionary with project structure information
        """
        try:
            structure = {
                "project_root": self.project_root,
                "features_dir": self.features_dir,
                "tests_dir": self.tests_dir,
                "feature_files": self.list_feature_files(),
                "test_scripts": self.list_test_scripts()
            }
            
            return structure
            
        except Exception as e:
            logger.error(f"Failed to get project structure: {str(e)}")
            return {}
