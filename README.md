# Local AI Agent with Ollama

A Python-based AI agent that uses Ollama for LLM inference and dynamically loads skills from markdown files.

## Project Structure

```
agent.py              # Main agent implementation
skills/               # Skill definitions (markdown files with YAML + Python)
  ├── calculator.md
  ├── read_file.md
  ├── write_file.md
  └── get_datetime.md
test.txt              # Test file (contains number 6)
venv/                 # Virtual environment
```

## Setup & Requirements

1. **Install Ollama**: Download from https://ollama.ai
2. **Start Ollama**: Run `ollama serve` in a terminal
3. **Pull Model**: Run `ollama pull llama3.1` (or configure a different model in agent.py)
4. **Dependencies**: requests, pyyaml (already installed in venv)

## Running the Agent

```bash
# Activate virtual environment
venv\Scripts\activate

# Run the agent
python agent.py
```

## Example Usage

When prompted, enter a goal like:
```
Read the file test.txt, multiply the number inside by 17, then write the result to output.txt
```

The agent will:
1. Load skills from markdown files
2. Parse YAML frontmatter to extract tool descriptions
3. Execute Python code blocks to register functions
4. Send messages to Ollama with tool definitions
5. Execute tools as needed and iterate until complete

## How Skills Work

Each skill is a markdown file in `skills/` with:

**Format:**
```markdown
---
name: skill_name
description: What this skill does
parameters:
  - name: param1
    type: string
    description: Parameter description
    required: true
---

\`\`\`python
def skill_name(param1: str) -> str:
    # Implementation here
    return result
\`\`\`
```

**Supported Tool Calls:**
- `calculator(expression)` - Evaluate math expressions
- `read_file(path)` - Read file contents
- `write_file(path, content)` - Write to files
- `get_datetime()` - Get current date/time

## Configuration

Edit constants in `agent.py`:
- `OLLAMA_API_URL` - Ollama endpoint (default: http://localhost:11434/api/chat)
- `MODEL_NAME` - LLM model to use (default: llama3.1)
- `MAX_ITERATIONS` - Max agent loop iterations (default: 10)

## Troubleshooting

**"Could not connect to Ollama"**
- Make sure `ollama serve` is running
- Verify Ollama is accessible at http://localhost:11434

**"Model not found"**
- Run `ollama pull llama3.1` (or your configured model)
- Check model name matches: `ollama list`
