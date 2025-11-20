import os


folders = [
    "researchgen",
    "researchgen/app",
    "researchgen/app/agents"
]


files = [
    "researchgen/requirements.txt",
    "researchgen/Dockerfile",
    "researchgen/README.md",
    "researchgen/app/main.py",
    "researchgen/app/utils.py",
    "researchgen/app/models.py",
    "researchgen/app/agents/search_agent.py",
    "researchgen/app/agents/extraction_agent.py",
    "researchgen/app/agents/reasoning_agent.py",
    "researchgen/app/agents/report_agent.py",
    "researchgen/app/agents/orchestrator.py"
]



def create_project():
    print("Creating ResearchGen AI project...\n")

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created folder: {folder}")

    for file_path in files:
        with open(file_path, "w") as f:
            pass
        print(f"Created empty file: {file_path}")

    print("\nResearchGen AI project structure created successfully!")


if __name__ == "__main__":
    create_project()
