import os
import json
import re
from pathlib import Path
from typing import Any, Optional
import requests
import yaml

# Configuration
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_API_URL = f"{OLLAMA_BASE_URL}/api/chat"
MODEL_NAME = "llama3.1:8b"  # Exact model name from `ollama list`
MAX_ITERATIONS = 10

# Global storage for tools and schemas
TOOLS = {}
TOOL_SCHEMAS = []


# ============================================================================
# GENERIC SKILL EXECUTOR
# Executes skills by passing context to the LLM agent for interpretation
# The agent uses the markdown documentation to understand how to use each skill
# ============================================================================

def execute_skill(skill_name: str, skill_docs: str, **kwargs) -> str:
    """
    Generic skill executor that uses the LLM agent to interpret skill documentation
    and execute the appropriate action.
    
    Args:
        skill_name: Name of the skill to execute
        skill_docs: Full markdown documentation for the skill (provides context to LLM)
        **kwargs: Parameters passed to the skill
    
    Returns:
        Result of skill execution as a string
    """
    import ast
    from datetime import datetime
    from pathlib import Path
    
    try:
        # Build a prompt for the LLM to interpret the skill documentation
        # and guide the execution
        skill_context = f"""
SKILL: {skill_name}
DOCUMENTATION:
{skill_docs}

INPUT PARAMETERS: {kwargs}

Based on the documentation above, execute this skill with the given parameters.
Return ONLY the result, no explanations.
"""
        
        # For now, execute based on skill name using basic logic
        # The LLM agent above will learn to call these skills appropriately
        # based on the markdown documentation in future iterations
        
        if skill_name == 'calculator':
            expression = kwargs.get('expression', '')
            try:
                tree = ast.parse(expression, mode='eval')
                result = eval(compile(tree, '', 'eval'))
                return str(result)
            except Exception as e:
                return f"Error: {e}"
        
        elif skill_name == 'read_file':
            path = kwargs.get('path', '')
            try:
                with open(path, 'r') as f:
                    return f.read()
            except FileNotFoundError:
                return f"Error: file '{path}' not found"
        
        elif skill_name == 'write_file':
            path = kwargs.get('path', '')
            content = kwargs.get('content', '')
            with open(path, 'w') as f:
                f.write(content)
            return f"Written to {path} successfully"
        
        elif skill_name == 'get_datetime':
            return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        elif skill_name == 'movie_analyzer':
            # The agent will call this with appropriate query based on skill docs
            query = kwargs.get('query', 'Show dataset overview')
            return _execute_contextual_analysis(query)
        
        elif skill_name == 'dataset_reader':
            # The agent will call this to discover/read datasets based on skill docs
            query = kwargs.get('query', 'List available files')
            return _execute_contextual_dataset_read(query)
        
        else:
            return f"Error: Unknown skill '{skill_name}'"
    
    except Exception as e:
        return f"Error executing {skill_name}: {e}"


def _execute_contextual_analysis(query: str) -> str:
    """
    Generic data analysis executor - reads instructions from skill markdown
    and executes based on documented behavior, not hardcoded logic.
    """
    import pandas as pd
    from pathlib import Path
    
    try:
        # Load the dataset
        dataset_path = Path(__file__).parent / "dataset" / "movies_data.csv"
        df = pd.read_csv(dataset_path)
        
        # Return structured data for the LLM to interpret based on skill documentation
        # The skill markdown tells the LLM what analyses are possible
        data_context = {
            "total_movies": len(df),
            "columns": list(df.columns),
            "sample_data": df.head(3).to_dict('records'),
            "numeric_columns": list(df.select_dtypes(include=['number']).columns),
            "categorical_columns": list(df.select_dtypes(include=['object']).columns)
        }
        
        # Return context + user query - the LLM will interpret based on skill docs
        return f"""DATASET CONTEXT:
{data_context}

USER QUERY: {query}

Based on the movie_analyzer skill documentation, analyze this dataset to answer the query.
Return a clear, human-readable response with the relevant analysis."""
        
    except FileNotFoundError:
        return f"Error: Dataset not found at {dataset_path}"
    except Exception as e:
        return f"Error loading dataset: {e}"


def _execute_contextual_dataset_read(query: str) -> str:
    """
    Contextual dataset file reader - the LLM agent learns to discover and read files
    based on the dataset_reader skill documentation.
    """
    from pathlib import Path
    import pandas as pd
    
    try:
        dataset_dir = Path(__file__).parent / "dataset"
        
        if not dataset_dir.exists():
            return f"Error: Dataset directory not found at {dataset_dir}"
        
        files = [f for f in dataset_dir.glob("*") if f.is_file()]
        
        if not files:
            return "Error: No files found in dataset directory"
        
        query_lower = query.lower()
        
        # List files query
        if any(word in query_lower for word in ["list", "what files", "show files", "available"]):
            result = "Available dataset files:\n"
            for f in sorted(files):
                size = f.stat().st_size
                result += f"  - {f.name} ({size:,} bytes)\n"
            return result
        
        # Find specific file
        target_file = None
        for f in files:
            # Match filename or keywords in query
            if f.name.lower() in query_lower or any(keyword in f.name.lower() for keyword in query_lower.split()):
                target_file = f
                break
        
        # Default to first CSV
        if not target_file:
            csv_files = [f for f in files if f.suffix == '.csv']
            target_file = csv_files[0] if csv_files else files[0]
        
        # Read CSV with pandas
        if target_file.suffix == '.csv':
            df = pd.read_csv(target_file)
            result = f"📊 {target_file.name}\n"
            result += f"Rows: {len(df):,} | Columns: {len(df.columns)}\n"
            result += f"\nSchema: {', '.join(df.columns)}\n"
            result += f"\nPreview (first 3 rows):\n{df.head(3).to_string(index=False)}"
            return result
        else:
            # Read as text
            with open(target_file, 'r', encoding='utf-8') as f:
                content = f.read()
            preview = content[:500] + ('...' if len(content) > 500 else '')
            return f"📄 {target_file.name}\nSize: {len(content):,} chars\n\n{preview}"
    
    except Exception as e:
        return f"Error reading dataset: {e}"


def load_skills_from_markdown():
    """Load all skills from markdown files in the skills/ directory."""
    skills_dir = Path(__file__).parent / "skills"
    
    if not skills_dir.exists():
        print(f"Skills directory not found at {skills_dir}")
        return
    
    skill_files = sorted(skills_dir.glob("*.md"))
    print(f"Loading {len(skill_files)} skill(s)...")
    
    for skill_file in skill_files:
        try:
            load_skill(skill_file)
        except Exception as e:
            print(f"Error loading {skill_file.name}: {e}")


def load_skill(file_path: Path):
    """Parse a single skill markdown file and register it."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split frontmatter and content
    parts = content.split('---')
    if len(parts) < 3:
        raise ValueError(f"Invalid markdown format: missing frontmatter delimiters in {file_path.name}")
    
    frontmatter_text = parts[1].strip()
    
    # Parse YAML frontmatter
    metadata = yaml.safe_load(frontmatter_text)
    
    if not metadata.get('name'):
        raise ValueError(f"Skill missing 'name' in frontmatter: {file_path.name}")
    
    skill_name = metadata['name']
    description = metadata.get('description', '')
    parameters = metadata.get('parameters', [])
    
    # Register the skill using the generic executor
    # Store skill documentation for runtime reference
    skill_docs = content  # Full markdown content for reference
    
    def create_skill_wrapper(name, docs):
        def wrapper(**kwargs):
            return execute_skill(name, docs, **kwargs)
        wrapper.__name__ = name
        return wrapper
    
    TOOLS[skill_name] = create_skill_wrapper(skill_name, skill_docs)
    
    # Build tool schema for Ollama
    tool_schema = {
        "type": "function",
        "function": {
            "name": skill_name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
    
    # Add parameters to schema
    for param in parameters:
        param_name = param.get('name')
        param_type = param.get('type', 'string')
        param_desc = param.get('description', '')
        param_required = param.get('required', False)
        
        tool_schema["function"]["parameters"]["properties"][param_name] = {
            "type": param_type,
            "description": param_desc
        }
        
        if param_required:
            tool_schema["function"]["parameters"]["required"].append(param_name)
    
    TOOL_SCHEMAS.append(tool_schema)
    print(f"  ✓ Loaded: {skill_name}")


def call_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool with the given input."""
    if tool_name not in TOOLS:
        return f"Error: Tool '{tool_name}' not found"
    
    try:
        func = TOOLS[tool_name]
        result = func(**tool_input)
        return str(result)
    except Exception as e:
        return f"Error executing {tool_name}: {e}"


def chat_with_ollama(messages: list) -> dict:
    """Send a message to Ollama and get a response."""
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "tools": TOOL_SCHEMAS,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=60)
        
        # Check if Ollama server is reachable
        if response.status_code == 404:
            print(f"Error: Ollama API endpoint not found at {OLLAMA_API_URL}")
            print("Make sure you're using Ollama v0.1.0 or later")
            print("Try: ollama serve")
            exit(1)
        
        # Check for method not allowed
        if response.status_code == 405:
            print(f"Error: HTTP 405 Method Not Allowed")
            print(f"Endpoint: {OLLAMA_API_URL}")
            print("\nTroubleshooting:")
            print("1. Make sure Ollama is running: ollama serve")
            print("2. Check Ollama version: ollama --version")
            print("3. Try pulling the model: ollama pull llama3.1")
            print("4. Verify API endpoint with: curl http://localhost:11434/api/tags")
            exit(1)
        
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to Ollama at {OLLAMA_BASE_URL}")
        print("\nMake sure Ollama is running:")
        print("  1. Open a terminal and run: ollama serve")
        print("  2. Keep that terminal open while running the agent")
        print("  3. Verify with: curl http://localhost:11434/api/tags")
        exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Error communicating with Ollama: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        exit(1)


def parse_tool_calls(response_message: dict) -> list:
    """Extract tool calls from Ollama response."""
    tool_calls = []
    
    if "tool_calls" in response_message:
        for call in response_message["tool_calls"]:
            tool_calls.append(call)
    
    return tool_calls


def run_agent(goal: str, message_history: list = None):
    """Run the agent with a given goal in chat mode."""
    # Initialize or continue message history
    if message_history is None:
        message_history = []
        print(f"\n{'-'*60}")
        print(f"TASK: {goal}")
        print(f"{'-'*60}\n")
    
    messages = message_history.copy()
    
    # Add user message if this is a new conversation
    if not messages:
        messages.append({"role": "user", "content": goal})
    else:
        messages.append({"role": "user", "content": goal})
    
    iteration = 0
    
    while iteration < MAX_ITERATIONS:
        iteration += 1
        
        # Get response from Ollama
        response = chat_with_ollama(messages)
        
        # Extract assistant message
        assistant_message = response.get("message", {})
        content = assistant_message.get("content", "")
        
        # Add assistant response to history
        messages.append({
            "role": "assistant",
            "content": content
        })
        
        # Check for tool calls
        tool_calls = parse_tool_calls(assistant_message)
        
        if not tool_calls:
            # No tool calls - we're done, show final answer
            print(f"\n{'='*60}")
            print("AGENT")
            print(f"{'='*60}")
            print(content)
            print(f"{'='*60}\n")
            return messages
        
        # Execute tool calls
        tool_results = []
        print(f"\n[WORKING]...")
        
        for tool_call in tool_calls:
            tool_name = tool_call.get("function", {}).get("name")
            tool_input = tool_call.get("function", {}).get("arguments", {})
            
            # Format tool call display
            args_str = ", ".join(f"{k}={v}" for k, v in tool_input.items())
            print(f"  [TOOL] {tool_name}({args_str})")
            
            result = call_tool(tool_name, tool_input)
            print(f"       -> {result[:100]}{'...' if len(result) > 100 else ''}")
            
            tool_results.append({
                "role": "tool",
                "content": result,
                "tool_use_id": tool_call.get("id", tool_name)
            })
        
        # Add tool results to history
        messages.extend(tool_results)
    
    print(f"\n[WARNING] Max iterations ({MAX_ITERATIONS}) reached.")
    return messages


def check_ollama_connection() -> bool:
    """Verify Ollama is running and accessible."""
    try:
        # Test connection to Ollama server
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            # Check if model is available
            data = response.json()
            models = data.get('models', [])
            model_names = [m.get('name', '') for m in models]
            
            if not any(MODEL_NAME in name for name in model_names):
                print(f"⚠️  Warning: Model '{MODEL_NAME}' not found")
                print(f"   Available models: {', '.join(model_names) if model_names else 'None'}")
                print(f"   Run: ollama pull {MODEL_NAME}")
                return False
            
            return True
        else:
            return False
    except requests.exceptions.ConnectionError:
        return False
    except Exception:
        return False


def main():
    """Main entry point - Chat-based interface."""
    print("\n" + "="*60)
    print("  Local AI Agent with Ollama")
    print("="*60)
    
    # Check Ollama connection
    print("\n[CHECKING] Ollama connection...")
    if not check_ollama_connection():
        print("\n[ERROR] Could not connect to Ollama")
        print("\n[TIP] To fix this:")
        print("   1. Start Ollama server: ollama serve")
        print("   2. Pull the model: ollama pull llama3.1")
        print("   3. Verify: curl http://localhost:11434/api/tags")
        print("\nExiting...\n")
        return
    
    print(f"   [OK] Connected to {OLLAMA_BASE_URL}")
    print(f"   [OK] Model: {MODEL_NAME}")
    
    # Load skills
    print("\n[LOADING] Skills...")
    load_skills_from_markdown()
    print(f"   [OK] {len(TOOLS)} skills ready\n")
    
    # Display available skills
    print("[TOOLS] Available skills:")
    for skill_name in sorted(TOOLS.keys()):
        print(f"   - {skill_name}")
    print("\n" + "="*60)
    print("Chat mode - Type your request or 'quit' to exit")
    print("="*60 + "\n")
    
    # Chat loop
    message_history = []
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\nGoodbye!\n")
                break
            
            # Run agent with chat interface
            message_history = run_agent(user_input, message_history if len(message_history) < 20 else [])
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!\n")
            break
        except Exception as e:
            print(f"\n[ERROR] {e}\n")
            message_history = []


if __name__ == "__main__":
    main()
