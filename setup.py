"""Scaffold and verify the directory and file layout for self_evolving_multi_agent_swe.

Resolves the repository root from `src/utils/setup_project_structure.py` and creates
all required directories (with `.gitkeep` placeholders in empty folders) and root/template
files without overwriting existing artifacts.
"""

from pathlib import Path

# Resolve project root: setup_project_structure.py -> utils -> src -> project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Directories to create
DIRECTORIES = [
    # GitHub configuration
    ".github/workflows",
    ".github/ISSUE_TEMPLATE",
    # Frozen v1.0.0 40-scenario benchmark & audit tools
    "dataset/archive",
    "dataset/result",
    "dataset/scenarios",
    "dataset/scripts",
    # Scalable deployments
    "deploy/docker",
    "deploy/k8s",
    # Core multi-agent & memory framework
    "src/agents",
    "src/graph",
    "src/memory",
    "src/utils",
    "src/schemas",
    # Baselines, ablations, and metrics runners
    "experiments/baselines",
    "experiments/ablations",
    "experiments/evaluation",
    "experiments/configs",
    # M.Tech thesis chapters, LaTeX tables/figures & slides
    "thesis",
    # Unit and integration tests
    "tests/unit",
    "tests/integration",
    # frontend
    "frontend",
]

# Files to create if missing
FILES = [
    # Root files
    "README.md",
    "setup.py",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "RELEASE_NOTES.md",
    "pyproject.toml",
    "requirements.txt",
    "LICENSE",
    ".gitignore",
    # GitHub templates & ownership
    ".github/CODEOWNERS",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    # Dataset root artifacts
    "dataset/CHANGELOG.md",
    "dataset/dataset.json",
    "dataset/schema.json",
    # Package initializers
    "src/__init__.py",
    "src/agents/__init__.py",
    "src/graph/__init__.py",
    "src/memory/__init__.py",
    "src/utils/__init__.py",
    "src/schemas/__init__.py",
    "tests/__init__.py",
    "tests/unit/__init__.py",
    "tests/integration/__init__.py",
]


def setup_project_structure(root: Path = PROJECT_ROOT) -> None:
    """Create missing project directories and placeholder files idempotently."""
    for rel_dir in DIRECTORIES:
        dir_path = root / rel_dir
        if not dir_path.exists():
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"Created directory: {rel_dir}/")
        else:
            print(f"Skipped directory: {rel_dir}/ already exists")

    for rel_file in FILES:
        file_path = root / rel_file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if not file_path.exists():
            file_path.touch()
            print(f"Created file:      {rel_file}")
        else:
            print(f"Skipped file:      {rel_file} already exists")

    # Add .gitkeep to any leaf directories that are still completely empty
    for rel_dir in DIRECTORIES:
        dir_path = root / rel_dir
        if not any(dir_path.iterdir()):
            gitkeep = dir_path / ".gitkeep"
            gitkeep.touch()
            print(f"Added placeholder: {rel_dir}/.gitkeep")

    print("\nProject structure updated successfully!")


if __name__ == "__main__":
    setup_project_structure()