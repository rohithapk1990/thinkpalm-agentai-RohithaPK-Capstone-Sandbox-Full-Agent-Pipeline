"""
JiraTool - Handle Jira integration for test automation pipeline
Creates tickets, updates status, adds comments based on test results
"""
import os
import logging
import requests
from typing import Optional, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class JiraTool:
    """Tool for Jira operations in test automation pipeline"""
    
    @staticmethod
    def extract_text_from_adf(adf_json):
        """
        Extract plain text from Atlassian Document Format (ADF) JSON
        
        Args:
            adf_json: ADF JSON object or string
        
        Returns:
            Plain text string
        """
        if not adf_json:
            return ""
        
        # If it's already a string, return it
        if isinstance(adf_json, str):
            return adf_json
        
        # If it's a dict with type "doc", extract content
        if isinstance(adf_json, dict):
            if adf_json.get("type") == "doc":
                content = adf_json.get("content", [])
                return JiraTool.extract_text_from_adf(content)
            elif "text" in adf_json:
                return adf_json["text"]
            elif "content" in adf_json:
                return JiraTool.extract_text_from_adf(adf_json["content"])
        
        # If it's a list, recursively extract text from each item
        if isinstance(adf_json, list):
            texts = []
            for item in adf_json:
                text = JiraTool.extract_text_from_adf(item)
                if text:
                    texts.append(text)
            return " ".join(texts)
        
        return ""
    
    def __init__(self, jira_url: str = None, jira_email: str = None, jira_api_token: str = None):
        """
        Initialize Jira tool with connection parameters
        
        Args:
            jira_url: Base URL for Jira instance (e.g., https://your-domain.atlassian.net)
            jira_email: Email for Jira authentication
            jira_api_token: API token for Jira authentication
        """
        self.jira_url = os.getenv('JIRA_URL', jira_url)
        self.jira_email = os.getenv('JIRA_EMAIL', jira_email)
        self.jira_api_token = os.getenv('JIRA_API_TOKEN', jira_api_token)
        
        if self.jira_url and self.jira_email and self.jira_api_token:
            self.auth = (self.jira_email, self.jira_api_token)
            self.headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            }
            logger.info(f"JiraTool initialized with URL: {self.jira_url}")
        else:
            self.auth = None
            self.headers = None
            logger.warning("JiraTool initialized without credentials - will use mock mode")
    
    def create_ticket(self, project_key: str, summary: str, description: str, 
                     issue_type: str = "Bug", priority: str = "Medium") -> Optional[str]:
        """
        Create a Jira ticket
        
        Args:
            project_key: Jira project key (e.g., "TEST")
            summary: Ticket summary/title
            description: Ticket description
            issue_type: Type of issue (Bug, Task, Story, etc.)
            priority: Priority level (Low, Medium, High, Critical)
        
        Returns:
            Issue key if successful, None otherwise
        """
        if not self.auth:
            logger.info(f"Mock mode: Would create ticket - {project_key}: {summary}")
            return f"MOCK-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        try:
            url = f"{self.jira_url}/rest/api/3/issue"
            
            payload = {
                "fields": {
                    "project": {
                        "key": project_key
                    },
                    "summary": summary,
                    "description": {
                        "type": "doc",
                        "version": 1,
                        "content": [
                            {
                                "type": "paragraph",
                                "content": [
                                    {
                                        "type": "text",
                                        "text": description
                                    }
                                ]
                            }
                        ]
                    },
                    "issuetype": {
                        "name": issue_type
                    },
                    "priority": {
                        "name": priority
                    }
                }
            }
            
            response = requests.post(url, json=payload, auth=self.auth, headers=self.headers)
            
            if response.status_code == 201:
                issue_key = response.json()['key']
                logger.info(f"Created Jira ticket: {issue_key}")
                return issue_key
            else:
                logger.error(f"Failed to create ticket: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"Error creating Jira ticket: {str(e)}")
            return None
    
    def update_status(self, issue_key: str, status: str) -> bool:
        """
        Update the status of a Jira ticket
        
        Args:
            issue_key: Jira issue key (e.g., "TEST-123")
            status: New status (To Do, In Progress, Done, etc.)
        
        Returns:
            True if successful, False otherwise
        """
        if not self.auth:
            logger.info(f"Mock mode: Would update status for {issue_key} to {status}")
            return True
        
        try:
            # First, get the transition ID for the desired status
            url = f"{self.jira_url}/rest/api/3/issue/{issue_key}/transitions"
            response = requests.get(url, auth=self.auth, headers=self.headers)
            
            if response.status_code != 200:
                logger.error(f"Failed to get transitions: {response.status_code}")
                return False
            
            transitions = response.json()['transitions']
            transition_id = None
            
            for transition in transitions:
                if transition['to']['name'] == status:
                    transition_id = transition['id']
                    break
            
            if not transition_id:
                logger.error(f"Status '{status}' not found in available transitions")
                return False
            
            # Now perform the transition
            payload = {
                "transition": {
                    "id": transition_id
                }
            }
            
            response = requests.post(url, json=payload, auth=self.auth, headers=self.headers)
            
            if response.status_code == 204:
                logger.info(f"Updated status of {issue_key} to {status}")
                return True
            else:
                logger.error(f"Failed to update status: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"Error updating Jira ticket status: {str(e)}")
            return False
    
    def add_comment(self, issue_key: str, comment: str) -> bool:
        """
        Add a comment to a Jira ticket
        
        Args:
            issue_key: Jira issue key (e.g., "TEST-123")
            comment: Comment text
        
        Returns:
            True if successful, False otherwise
        """
        if not self.auth:
            logger.info(f"Mock mode: Would add comment to {issue_key}: {comment}")
            return True
        
        try:
            url = f"{self.jira_url}/rest/api/3/issue/{issue_key}/comment"
            
            payload = {
                "body": {
                    "type": "doc",
                    "version": 1,
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [
                                {
                                    "type": "text",
                                    "text": comment
                                }
                            ]
                        }
                    ]
                }
            }
            
            response = requests.post(url, json=payload, auth=self.auth, headers=self.headers)
            
            if response.status_code == 201:
                logger.info(f"Added comment to {issue_key}")
                return True
            else:
                logger.error(f"Failed to add comment: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"Error adding comment to Jira ticket: {str(e)}")
            return False
    
    def get_issue(self, issue_key: str) -> Optional[Dict[str, Any]]:
        """
        Get details of a Jira ticket
        
        Args:
            issue_key: Jira issue key (e.g., "TEST-123")
        
        Returns:
            Issue details dictionary or None
        """
        if not self.auth:
            logger.info(f"Mock mode: Would get details for {issue_key}")
            return {"key": issue_key, "summary": "Mock ticket", "description": "Mock description", "status": {"name": "To Do"}}
        
        try:
            url = f"{self.jira_url}/rest/api/3/issue/{issue_key}"
            response = requests.get(url, auth=self.auth, headers=self.headers)
            
            if response.status_code == 200:
                issue_data = response.json()
                
                # Validate that the response has the expected fields
                if "fields" not in issue_data:
                    logger.error(f"Jira response missing 'fields' key for {issue_key}")
                    return None
                
                fields = issue_data["fields"]
                summary = fields.get("summary", "")
                description_raw = fields.get("description", "")
                
                # Extract plain text from ADF description
                description = self.extract_text_from_adf(description_raw)
                
                if not summary and not description:
                    logger.error(f"Jira issue {issue_key} has empty summary and description")
                    return None
                
                # Return the full issue data with fields at top level for easier access
                return {
                    "key": issue_data.get("key"),
                    "summary": summary,
                    "description": description,
                    "status": fields.get("status", {}).get("name", "Unknown"),
                    "raw": issue_data
                }
            else:
                logger.error(f"Failed to get issue: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting Jira ticket: {str(e)}")
            return None
    
    def search_issues(self, jql: str) -> Optional[list]:
        """
        Search for Jira tickets using JQL query
        
        Args:
            jql: JQL query string (e.g., "project=TEST AND status=Done")
        
        Returns:
            List of matching issues or None
        """
        if not self.auth:
            logger.info(f"Mock mode: Would search with JQL: {jql}")
            return []
        
        try:
            url = f"{self.jira_url}/rest/api/3/search"
            
            payload = {
                "jql": jql,
                "maxResults": 50
            }
            
            response = requests.post(url, json=payload, auth=self.auth, headers=self.headers)
            
            if response.status_code == 200:
                issues = response.json()['issues']
                logger.info(f"Found {len(issues)} issues matching JQL")
                return issues
            else:
                logger.error(f"Failed to search issues: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error searching Jira tickets: {str(e)}")
            return None
    
    def create_test_failure_ticket(self, test_name: str, error_message: str, 
                                   feature: str, project_key: str = "TEST") -> Optional[str]:
        """
        Create a Jira ticket for a test failure
        
        Args:
            test_name: Name of the failed test
            error_message: Error message from test failure
            feature: Feature being tested
            project_key: Jira project key
        
        Returns:
            Issue key if successful, None otherwise
        """
        summary = f"Test Failure: {test_name}"
        
        description = f"""Test failed for feature: {feature}

Test Name: {test_name}

Error Details:
{error_message}

Timestamp: {datetime.now().isoformat()}

This ticket was automatically created by the Agentic QA Automation Pipeline."""
        
        return self.create_ticket(
            project_key=project_key,
            summary=summary,
            description=description,
            issue_type="Bug",
            priority="High"
        )
    
    def add_test_results_comment(self, issue_key: str, test_results: Dict[str, Any]) -> bool:
        """
        Add test results as a comment to a Jira ticket
        
        Args:
            issue_key: Jira issue key
            test_results: Test results dictionary
        
        Returns:
            True if successful, False otherwise
        """
        stats = test_results.get('stats', {})
        
        comment = f"""Test Execution Results

Total Tests: {stats.get('total', 0)}
Passed: {stats.get('passed', 0)}
Failed: {stats.get('failed', 0)}
Skipped: {stats.get('skipped', 0)}

Timestamp: {datetime.now().isoformat()}

This comment was automatically added by the Agentic QA Automation Pipeline."""
        
        return self.add_comment(issue_key, comment)
