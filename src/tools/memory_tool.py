"""
MemoryTool - Persistent storage for test automation pipeline
Stores: feature input, test cases, scripts, execution results
"""
import json
import os
import logging
from datetime import datetime
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class MemoryTool:
    """Tool for persistent memory storage using JSON"""
    
    def __init__(self, memory_path: str = None):
        """Initialize memory tool with storage path"""
        if memory_path is None:
            # Default to project root memory directory
            # Get the directory containing this file (src/tools/)
            tools_dir = os.path.dirname(os.path.abspath(__file__))
            # Go up two levels to project root (tools/ -> src/ -> project root)
            src_dir = os.path.dirname(tools_dir)
            project_root = os.path.dirname(src_dir)
            memory_path = os.path.join(project_root, "src", "memory", "memory.json")

        self.memory_path = memory_path
        self.memory_dir = os.path.dirname(memory_path)
        
        # Ensure memory directory exists
        os.makedirs(self.memory_dir, exist_ok=True)
        
        # Initialize memory file if it doesn't exist
        if not os.path.exists(self.memory_path):
            self._initialize_memory()
    
    def _initialize_memory(self):
        """Create initial memory structure"""
        initial_data = {
            "runs": [],
            "last_updated": datetime.now().isoformat()
        }
        with open(self.memory_path, 'w') as f:
            json.dump(initial_data, f, indent=2)
        logger.info(f"Initialized memory at {self.memory_path}")
    
    def _load_memory(self) -> Dict[str, Any]:
        """Load memory from JSON file"""
        try:
            with open(self.memory_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load memory: {str(e)}")
            return {"runs": [], "last_updated": datetime.now().isoformat()}
    
    def _save_memory(self, data: Dict[str, Any]):
        """Save memory to JSON file"""
        try:
            data["last_updated"] = datetime.now().isoformat()
            with open(self.memory_path, 'w') as f:
                json.dump(data, f, indent=2)
            logger.info(f"Memory saved to {self.memory_path}")
        except Exception as e:
            logger.error(f"Failed to save memory: {str(e)}")
            raise
    
    def store(self, feature: str, test_cases: str, scripts: str, 
              execution_result: Optional[str] = None, coverage_analysis: Optional[str] = None) -> str:
        """
        Store a complete test generation run in memory
        
        Args:
            feature: Feature description
            test_cases: Generated Gherkin test cases
            scripts: Generated Playwright scripts
            execution_result: Test execution result (pass/fail/output)
            coverage_analysis: Coverage gap analysis
        
        Returns:
            run_id: Unique identifier for this run
        """
        try:
            memory = self._load_memory()
            
            # Generate unique run ID
            run_id = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # Create run entry
            run_entry = {
                "run_id": run_id,
                "timestamp": datetime.now().isoformat(),
                "feature": feature,
                "test_cases": test_cases,
                "scripts": scripts,
                "execution_result": execution_result,
                "coverage_analysis": coverage_analysis
            }
            
            # Add to memory
            memory["runs"].append(run_entry)
            self._save_memory(memory)
            
            logger.info(f"Stored run {run_id} in memory")
            return run_id
            
        except Exception as e:
            logger.error(f"Failed to store in memory: {str(e)}")
            raise
    
    def retrieve(self, run_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a specific run from memory
        
        Args:
            run_id: Unique identifier for the run
        
        Returns:
            Run data dictionary or None if not found
        """
        try:
            memory = self._load_memory()
            
            for run in memory["runs"]:
                if run["run_id"] == run_id:
                    logger.info(f"Retrieved run {run_id} from memory")
                    return run
            
            logger.warning(f"Run {run_id} not found in memory")
            return None
            
        except Exception as e:
            logger.error(f"Failed to retrieve from memory: {str(e)}")
            return None
    
    def retrieve_latest(self) -> Optional[Dict[str, Any]]:
        """
        Retrieve the most recent run from memory
        
        Returns:
            Latest run data dictionary or None if no runs exist
        """
        try:
            memory = self._load_memory()
            
            if memory["runs"]:
                latest_run = memory["runs"][-1]
                logger.info(f"Retrieved latest run {latest_run['run_id']} from memory")
                return latest_run
            
            logger.warning("No runs found in memory")
            return None
            
        except Exception as e:
            logger.error(f"Failed to retrieve latest from memory: {str(e)}")
            return None
    
    def retrieve_all(self) -> list:
        """
        Retrieve all runs from memory
        
        Returns:
            List of all run data dictionaries
        """
        try:
            memory = self._load_memory()
            logger.info(f"Retrieved {len(memory['runs'])} runs from memory")
            return memory["runs"]
            
        except Exception as e:
            logger.error(f"Failed to retrieve all from memory: {str(e)}")
            return []
    
    def update_execution_result(self, run_id: str, execution_result: str):
        """
        Update execution result for a specific run
        
        Args:
            run_id: Unique identifier for the run
            execution_result: Test execution result
        """
        try:
            memory = self._load_memory()
            
            for run in memory["runs"]:
                if run["run_id"] == run_id:
                    run["execution_result"] = execution_result
                    run["last_updated"] = datetime.now().isoformat()
                    self._save_memory(memory)
                    logger.info(f"Updated execution result for run {run_id}")
                    return True
            
            logger.warning(f"Run {run_id} not found for update")
            return False
            
        except Exception as e:
            logger.error(f"Failed to update execution result: {str(e)}")
            return False
    
    def update_coverage_analysis(self, run_id: str, coverage_analysis: str):
        """
        Update coverage analysis for a specific run
        
        Args:
            run_id: Unique identifier for the run
            coverage_analysis: Coverage gap analysis
        """
        try:
            memory = self._load_memory()
            
            for run in memory["runs"]:
                if run["run_id"] == run_id:
                    run["coverage_analysis"] = coverage_analysis
                    run["last_updated"] = datetime.now().isoformat()
                    self._save_memory(memory)
                    logger.info(f"Updated coverage analysis for run {run_id}")
                    return True
            
            logger.warning(f"Run {run_id} not found for update")
            return False
            
        except Exception as e:
            logger.error(f"Failed to update coverage analysis: {str(e)}")
            return False
    
    def clear_memory(self):
        """Clear all memory entries"""
        try:
            self._initialize_memory()
            logger.info("Memory cleared")
        except Exception as e:
            logger.error(f"Failed to clear memory: {str(e)}")
            raise
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """
        Get statistics about memory usage
        
        Returns:
            Dictionary with memory statistics
        """
        try:
            memory = self._load_memory()
            
            stats = {
                "total_runs": len(memory["runs"]),
                "last_updated": memory["last_updated"],
                "runs_with_execution": sum(1 for run in memory["runs"] if run.get("execution_result")),
                "runs_with_coverage": sum(1 for run in memory["runs"] if run.get("coverage_analysis"))
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"Failed to get memory stats: {str(e)}")
            return {}
