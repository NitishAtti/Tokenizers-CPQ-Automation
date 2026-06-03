from pathlib import Path

folders = [
    "app/ui",
    "agents",
    "orchestrator",
    "rag",
    "prompts",
    "templates",
    "knowledge_base/conga_docs",
    "knowledge_base/architecture",
    "knowledge_base/metadata",
    "outputs/tdd",
    "outputs/sdd",
    "outputs/metadata",
    "outputs/code",
    "tests",
    "docs"
]

files = [
    "app/main.py",
    "app/config.py",
    "app/ui/streamlit_app.py",
    "agents/requirement_agent.py",
    "agents/tdd_agent.py",
    "agents/sdd_agent.py",
    "agents/metadata_agent.py",
    "agents/code_agent.py",
    "orchestrator/workflow.py",
    "rag/ingest.py",
    "rag/retriever.py",
    "rag/vectordb.py",
    "prompts/requirement_prompt.txt",
    "prompts/tdd_prompt.txt",
    "prompts/sdd_prompt.txt",
    "prompts/metadata_prompt.txt",
    "prompts/code_prompt.txt",
    "templates/tdd_template.md",
    "templates/sdd_template.md",
    "templates/metadata_schema.json",
    "docs/architecture.md",
    "docs/demo_script.md",
    "requirements.txt",
    "README.md",
    ".env",
    "run.py"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

for file in files:
    Path(file).touch(exist_ok=True)

print("Project structure created successfully!")