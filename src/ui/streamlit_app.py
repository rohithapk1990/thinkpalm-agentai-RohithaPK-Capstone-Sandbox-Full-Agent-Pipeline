"""
Streamlit UI for Agentic QA Automation Pipeline
Web-based interface for test generation and execution
"""
import sys
import os

# Add project root to path for imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

import streamlit as st
from orchestrator.pipeline import PipelineOrchestrator
from tools.memory_tool import MemoryTool
from tools.file_tool import FileTool
from tools.jira_tool import JiraTool

# Page configuration
st.set_page_config(
    page_title="Agentic QA Automation Pipeline",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = PipelineOrchestrator()
if 'memory_tool' not in st.session_state:
    st.session_state.memory_tool = MemoryTool()
if 'file_tool' not in st.session_state:
    st.session_state.file_tool = FileTool()
if 'jira_tool' not in st.session_state:
    st.session_state.jira_tool = JiraTool()
if 'last_results' not in st.session_state:
    st.session_state.last_results = None

# Main header
st.markdown('<div class="main-header">🤖 Agentic QA Automation Pipeline</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Page", ["Generate Tests", "Run Tests", "History", "Memory Stats", "Settings"])

# Generate Tests Page
if page == "Generate Tests":
    st.markdown('<div class="section-header">📝 Generate Test Cases & Scripts</div>', unsafe_allow_html=True)
    
    st.subheader("Input Source")
    input_source = st.radio(
        "Choose input source",
        ["Manual Feature Description", "Fetch from Jira"],
        horizontal=True
    )
    
    # Initialize session state for Jira
    if 'jira_feature_input' not in st.session_state:
        st.session_state.jira_feature_input = ""
    
    if input_source == "Fetch from Jira":
        st.subheader("Jira Integration")
        jira_url_input = st.text_input(
            "Jira URL",
            value=os.getenv("JIRA_URL", ""),
            placeholder="https://your-domain.atlassian.net"
        )
        jira_issue_key = st.text_input(
            "Jira Issue Key",
            placeholder="e.g., TEST-123"
        )
        
        if st.button("Fetch User Story from Jira", type="secondary"):
            if not jira_issue_key:
                st.error("Please enter a Jira issue key")
            else:
                with st.spinner("Fetching user story from Jira..."):
                    try:
                        # Temporarily update Jira URL if provided
                        if jira_url_input:
                            os.environ["JIRA_URL"] = jira_url_input
                        
                        # Fetch issue from Jira
                        issue = st.session_state.jira_tool.get_issue(jira_issue_key)
                        
                        st.info(f"Debug: Issue returned: {issue}")
                        
                        if issue:
                            # Extract description and summary as user story
                            summary = issue.get("summary", "")
                            description = issue.get("description", "")
                            
                            st.info(f"Debug: Summary: {summary}")
                            st.info(f"Debug: Description length: {len(description)}")
                            
                            st.session_state.jira_feature_input = f"{summary}\n\n{description}"
                            st.info(f"Debug: Set session_state.jira_feature_input, length: {len(st.session_state.jira_feature_input)}")
                            st.success(f"Successfully fetched user story from {jira_issue_key}")
                            st.info("User story loaded! Click 'Generate Gherkin testcases & script' to proceed.")
                            
                            # Force UI rerun to show the fetched story
                            st.rerun()
                        else:
                            st.error(f"Failed to fetch issue {jira_issue_key} from Jira")
                            st.session_state.jira_feature_input = ""
                    except Exception as e:
                        import traceback
                        st.error(f"Error fetching from Jira: {str(e)}")
                        st.error(f"Stack trace: {traceback.format_exc()}")
                        st.session_state.jira_feature_input = ""
        
        # Display fetched user story
        if st.session_state.jira_feature_input:
            st.markdown('<div class="info-box">✅ User story fetched successfully!</div>', unsafe_allow_html=True)
    
    # For Jira source, use the fetched user story from session state
    feature_input = ""
    if input_source == "Fetch from Jira":
        if not st.session_state.jira_feature_input:
            st.warning("No user story fetched yet. Please click 'Fetch User Story from Jira' button above.")
        else:
            # Display the fetched user story
            st.subheader("📝 User Story from Jira")
            st.text_area(
                "Feature Description",
                value=st.session_state.jira_feature_input,
                height=150,
                disabled=True,
                key="jira_display"
            )
            # Use session state directly for pipeline input
            feature_input = st.session_state.jira_feature_input
    
    # Common controls
    save_files = st.checkbox("Save Generated Files", value=True)
    
    # Generate button - handle both cases
    if input_source == "Fetch from Jira":
        generate_clicked = st.button("Generate Gherkin testcases & script", type="primary", key="jira_generate")
    else:
        with st.form("manual_form"):
            feature_input = st.text_area(
                "Feature Description",
                placeholder="e.g., Login functionality, Shopping cart operations, Checkout process",
                height=100,
                key="manual_input"
            )
            save_files = st.checkbox("Save Generated Files", value=True, key="manual_save")
            submit_button = st.form_submit_button("Generate Gherkin testcases & script", type="primary")
    
    # Handle pipeline execution
    if input_source == "Fetch from Jira" and generate_clicked:
        if not feature_input:
            st.error("Please fetch a user story from Jira first by clicking the 'Fetch User Story from Jira' button")
        else:
            with st.spinner("Running AI-powered pipeline..."):
                results = st.session_state.orchestrator.run_pipeline(
                    feature_description=feature_input,
                    save_files=save_files
                )
                st.session_state.last_results = results
            
            # Display results
            if results['success']:
                st.markdown('<div class="success-box">✅ Pipeline Completed Successfully!</div>', unsafe_allow_html=True)
                
                # Display Run ID
                st.info(f"Run ID: {results.get('run_id', 'N/A')}")
                
                # Display step results
                with st.expander("📊 Pipeline Steps", expanded=True):
                    for step in results['steps']:
                        status = "✅" if step['success'] else "❌"
                        st.write(f"{status} **{step['step'].replace('_', ' ').title()}**")
                        if not step['success']:
                            error_msg = step.get('error', 'Unknown error')
                            st.error(f"Error: {error_msg}")
                            
                            # Display stack trace if available
                            if step.get('stack_trace'):
                                with st.expander(f"🔍 Stack Trace for {step['step']}", expanded=False):
                                    st.code(step['stack_trace'], language='text')
                
                # Display generated content
                for step in results['steps']:
                    if step['step'] == 'generate_testcases' and step.get('success'):
                        with st.expander("📋 Generated Gherkin Test Cases", expanded=True):
                            st.code(step.get('gherkin_content', ''), language='gherkin')
                    
                    if step['step'] == 'generate_scripts' and step.get('success'):
                        with st.expander("🐍 Generated Playwright Scripts", expanded=True):
                            st.code(step.get('script_content', ''), language='python')
                    
                    if step['step'] == 'analyze_coverage' and step.get('success'):
                        with st.expander("🔍 Coverage Analysis", expanded=True):
                            st.markdown(step.get('coverage_analysis', 'No analysis available'))
                    
                    if step['step'] == 'store_memory' and step.get('success'):
                        with st.expander("🧠 Memory Storage", expanded=True):
                            st.info("Test data has been stored in memory for future reference")
                            if step.get('memory_id'):
                                st.info(f"Memory ID: {step.get('memory_id')}")
            else:
                st.markdown('<div class="error-box">❌ Pipeline Failed</div>', unsafe_allow_html=True)
                st.error(results.get('error', 'Unknown error'))
                
                # Display stack trace if available
                if results.get('stack_trace'):
                    with st.expander("🔍 Error Details (Stack Trace)", expanded=False):
                        st.code(results['stack_trace'], language='text')
    elif input_source == "Manual Feature Description" and submit_button:
        if not feature_input:
            st.error("Please enter a feature description")
        else:
            with st.spinner("Running AI-powered pipeline..."):
                results = st.session_state.orchestrator.run_pipeline(
                    feature_description=feature_input,
                    save_files=save_files
                )
                st.session_state.last_results = results
            
            # Display results
            if results['success']:
                st.markdown('<div class="success-box">✅ Pipeline Completed Successfully!</div>', unsafe_allow_html=True)
                
                # Display Run ID
                st.info(f"Run ID: {results.get('run_id', 'N/A')}")
                
                # Display step results
                with st.expander("📊 Pipeline Steps", expanded=True):
                    for step in results['steps']:
                        status = "✅" if step['success'] else "❌"
                        st.write(f"{status} **{step['step'].replace('_', ' ').title()}**")
                        if not step['success']:
                            error_msg = step.get('error', 'Unknown error')
                            st.error(f"Error: {error_msg}")
                            
                            # Display stack trace if available
                            if step.get('stack_trace'):
                                with st.expander(f"🔍 Stack Trace for {step['step']}", expanded=False):
                                    st.code(step['stack_trace'], language='text')
                
                # Display generated content
                for step in results['steps']:
                    if step['step'] == 'generate_testcases' and step.get('success'):
                        with st.expander("📋 Generated Gherkin Test Cases", expanded=True):
                            st.code(step.get('gherkin_content', ''), language='gherkin')
                    
                    if step['step'] == 'generate_scripts' and step.get('success'):
                        with st.expander("🐍 Generated Playwright Scripts", expanded=True):
                            st.code(step.get('script_content', ''), language='python')
                    
                    if step['step'] == 'analyze_coverage' and step.get('success'):
                        with st.expander("🔍 Coverage Analysis", expanded=True):
                            st.markdown(step.get('coverage_analysis', 'No analysis available'))
                    
                    if step['step'] == 'store_memory' and step.get('success'):
                        with st.expander("🧠 Memory Storage", expanded=True):
                            st.info("Test data has been stored in memory for future reference")
                            if step.get('memory_id'):
                                st.info(f"Memory ID: {step.get('memory_id')}")
            else:
                st.markdown('<div class="error-box">❌ Pipeline Failed</div>', unsafe_allow_html=True)
                st.error(results.get('error', 'Unknown error'))
                
                # Display stack trace if available
                if results.get('stack_trace'):
                    with st.expander("🔍 Error Details (Stack Trace)", expanded=False):
                        st.code(results['stack_trace'], language='text')

# Run Tests Page
elif page == "Run Tests":
    st.markdown('<div class="section-header">🧪 Run Tests</div>', unsafe_allow_html=True)
    
    # List available test files
    test_files = st.session_state.file_tool.list_test_scripts()
    
    if test_files:
        # Convert file names to human-readable labels
        def get_readable_label(filename):
            """Convert test file name to human-readable label"""
            # Remove .py extension
            name = filename.replace('.py', '')
            # Remove 'test_' prefix
            if name.startswith('test_'):
                name = name[5:]
            # Replace underscores with spaces
            label = name.replace('_', ' ')
            # Capitalize each word
            label = ' '.join(word.capitalize() for word in label.split())
            return label
        
        # Create mapping of labels to filenames
        test_file_mapping = {get_readable_label(f): f for f in test_files}
        readable_labels = sorted(test_file_mapping.keys())
        
        selected_label = st.selectbox("Select Module", readable_labels)
        selected_test = test_file_mapping[selected_label]
        
        if st.button("🏃 Run Selected Test", type="primary"):
            with st.spinner("Running tests..."):
                from tools.test_runner_tool import TestRunnerTool
                test_runner = TestRunnerTool()
                results = test_runner.run(selected_test, verbose=True)
            
            # Check if results exist and have expected structure
            if results is None:
                st.error("No results returned from test execution")
            elif not isinstance(results, dict):
                st.error(f"Unexpected result format: {type(results)}. Raw output: {str(results)[:500]}")
            elif 'success' not in results and 'status' not in results:
                st.error(f"Results missing 'success' and 'status' keys. Available keys: {list(results.keys())}")
            else:
                # Handle both old format (success) and new format (status)
                if 'status' in results:
                    # New format: {status, total_tests, passed, failed, errors, summary}
                    status = results['status'] == 'success'
                    total = results.get('total_tests', 0)
                    passed = results.get('passed', 0)
                    failed = results.get('failed', 0)
                    errors = results.get('errors', [])
                    summary = results.get('summary', '')
                    
                    # Summary header
                    if status:
                        st.markdown('<div class="success-box">✅ Tests Passed!</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="error-box">❌ Tests Failed</div>', unsafe_allow_html=True)
                    
                    # Test Summary
                    st.markdown("### Test Summary")
                    summary_col1, summary_col2, summary_col3 = st.columns(3)
                    summary_col1.metric("Total", total)
                    summary_col2.metric("Passed", passed, delta_color="normal")
                    summary_col3.metric("Failed", failed, delta_color="inverse")
                    
                    # Display summary
                    if summary:
                        st.info(summary)
                    
                    # Display errors
                    if errors:
                        st.markdown("### Errors")
                        for error in errors:
                            st.markdown(f"**✖** {error}")
                else:
                    # Old format: {success, returncode, stdout, stderr, command, stats, test_results}
                    stats = results.get('stats', {})
                    test_results = results.get('test_results', {})
                    
                    # Summary header
                    if results['success']:
                        st.markdown('<div class="success-box">✅ Tests Passed!</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="error-box">❌ Tests Failed</div>', unsafe_allow_html=True)
                    
                    # Test Summary
                    st.markdown("### Test Summary")
                    summary_col1, summary_col2, summary_col3 = st.columns(3)
                    summary_col1.metric("Total", stats.get('total', 0))
                    summary_col2.metric("Passed", stats.get('passed', 0), delta_color="normal")
                    summary_col3.metric("Failed", stats.get('failed', 0), delta_color="inverse")
                    
                    # Display failed tests with simplified error messages
                    failed_tests = test_results.get('failed', [])
                    if failed_tests:
                        st.markdown("### Failed Tests")
                        for test in failed_tests:
                            st.markdown(f"**✖ {test['name']}** → {test['error']}")
                    
                    # Display passed tests (collapsed)
                    passed_tests = test_results.get('passed', [])
                    if passed_tests:
                        with st.expander(f"✔ Passed Tests ({len(passed_tests)})"):
                            for test in passed_tests:
                                st.markdown(f"✔ {test['name']}")
                    
                    # Technical details (collapsed)
                    if results.get('stdout'):
                        with st.expander("📄 Technical Details (Raw Output)"):
                            st.text(results['stdout'])
                    
                    if results.get('stderr'):
                        with st.expander("❌ Error Logs (Raw)"):
                            st.text(results['stderr'])
    else:
        st.warning("No test files found. Generate tests first!")

# History Page
elif page == "History":
    st.markdown('<div class="section-header">📜 Execution History</div>', unsafe_allow_html=True)
    
    runs = st.session_state.memory_tool.retrieve_all()
    
    if runs:
        for run in reversed(runs):
            with st.expander(f"📅 {run['run_id']} - {run['feature']}", expanded=False):
                st.write(f"**Timestamp:** {run['timestamp']}")
                st.write(f"**Feature:** {run['feature']}")
                st.write(f"**Execution Result:** {run.get('execution_result', 'Not executed')}")
                
                with st.expander("📋 Test Cases"):
                    st.code(run.get('test_cases', 'N/A')[:500] + "..." if len(run.get('test_cases', '')) > 500 else run.get('test_cases', 'N/A'), language='gherkin')
                
                with st.expander("🐍 Scripts"):
                    st.code(run.get('scripts', 'N/A')[:500] + "..." if len(run.get('scripts', '')) > 500 else run.get('scripts', 'N/A'), language='python')
                
                with st.expander("🔍 Coverage Analysis"):
                    st.markdown(run.get('coverage_analysis', 'No analysis')[:500] + "..." if len(run.get('coverage_analysis', '')) > 500 else run.get('coverage_analysis', 'No analysis'))
    else:
        st.info("No execution history found. Generate tests first!")

# Memory Stats Page
elif page == "Memory Stats":
    st.markdown('<div class="section-header">💾 Memory Statistics</div>', unsafe_allow_html=True)
    
    stats = st.session_state.memory_tool.get_memory_stats()
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Runs", stats.get('total_runs', 0))
        st.metric("Last Updated", stats.get('last_updated', 'N/A'))
    with col2:
        st.metric("Runs with Execution", stats.get('runs_with_execution', 0))
        st.metric("Runs with Coverage", stats.get('runs_with_coverage', 0))
    
    if st.button("🗑️ Clear Memory"):
        if st.confirm("Are you sure you want to clear all memory? This cannot be undone."):
            st.session_state.memory_tool.clear_memory()
            st.success("Memory cleared successfully!")
            st.rerun()

# Settings Page
elif page == "Settings":
    st.markdown('<div class="section-header">⚙️ Settings</div>', unsafe_allow_html=True)
    
    st.subheader("OpenRouter API Configuration")
    st.info("Configure your OpenRouter API key in the `.env` file")
    
    st.code("""
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo
    """, language='bash')
    
    st.subheader("Project Information")
    project_structure = st.session_state.file_tool.get_project_structure()
    
    st.json(project_structure)
    
    st.subheader("Feature Files")
    feature_files = st.session_state.file_tool.list_feature_files()
    if feature_files:
        st.write(feature_files)
    else:
        st.write("No feature files found")
    
    st.subheader("Test Scripts")
    test_scripts = st.session_state.file_tool.list_test_scripts()
    if test_scripts:
        st.write(test_scripts)
    else:
        st.write("No test scripts found")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>AI-Powered Agentic QA Automation Pipeline | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)
