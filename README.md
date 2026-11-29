# Self-Evolving Multi-Agent Software Engineering System for Automotive Systems

## 🎯 Overview
Self-Evolving Multi-Agent Software Enginnering using LLMs , Long-Term Memory and Continual Learning.

## Folder structure and dependencies
### 📁 Repository Architecture
```plaintext
self_evolving_multi_agent_swe/
├── .github/
│   ├── workflows/                  # CI, PR checks, and benchmark/validation workflows
│   ├── ISSUE_TEMPLATE/             # Bug and feature templates
│   ├── CODEOWNERS                  # Code owner assignments
│   └── PULL_REQUEST_TEMPLATE.md    # Pull request template
├── dataset/                # Frozen v1.0.0 40-scenario benchmark & audit tools
│   ├── archive/
│   ├── result/
│   ├── scenarios/
│   ├── scripts/
│   ├── CHANGELOG.md
│   ├── dataset.json
│   └── schema.json
├── deploy/                 # Scalable deployements
│   ├── docker/             # Docker
│   ├── k8s/                # MiniKube Kubernetes
├── src/                    # Core multi-agent & memory framework
│   ├── agents/             # A_decomp, A_gen, A_test, and Stage 0 ingestion/retrieval
│   ├── graph/              # LangGraph state blackboard, G_trace gate & routing
│   ├── memory/             # Working, semantic vector, M_episodic & paired gate
│   ├── utils/              # Utils files
│   └── schemas/            # Pydantic / runtime validation models
├── experiments/            # Baselines, ablations, and metrics runners
│   ├── baselines/          # Monolithic LLM vs. Generic MAS vs. Proposed MAS
│   ├── ablations/          # Variants A1–A5 runners
│   ├── evaluation/         # Pass@1, CodeBLEU, S_judge, tau_graph, BWT, rho_defect, AIP
│   └── configs/            # Model & hardware profiles (Qwen3.5-9B, Qwen3.8-27B, gpt-oss-20b)
├── thesis/                 # M.Tech report chapters, LaTeX tables/figures & slides
│   ├── architecture/v1/               
│   ├── asset/               
│   ├── guide/               
│   ├── setup/               
│   └── report/        # Integration tests
├── tests/                  # Unit and integration tests
│   ├── unit/               # Unit tests
│   └── integration/        # Integration tests
├── frontend/                  # Unit and integration tests
├── README.md
├── setup.py                
├── CONTRIBUTING.md
├── SECURITY.md
├── RELEASE_NOTES.md
├── pyproject.toml
├── requirements
├── LICENSE
└──.gitignore
```

### Github Actions
```plaintext
.github/
├── workflows/                      # CI, PR checks, and benchmark/validation workflows
│   ├── auto-pr-to-main.yml
│   └── auto-pr-to-test.yml
├── ISSUE_TEMPLATE/                 # Bug and feature templates
│   ├── bug_report.md
│   └── feature_request.md
├── CODEOWNERS                      # Code owner assignments
└── PULL_REQUEST_TEMPLATE.md        # Pull request template
```
### src
```plaintext
src/                                # Core multi-agent & memory framework
├── agents/                         # A_decomp, A_gen, A_test, and Stage 0 ingestion/retrieval
├── graph/                          # LangGraph state blackboard, G_trace gate & routing
├── memory/                         # Working, semantic vector, M_episodic & paired gate
├── utils/                          # Utility modules
│   └── logger.py
└── schemas/                        # Pydantic / runtime validation models
```

### Dataset
```plaintext
dataset/
├── schema.json                         # Top-level JSON schema definition
├── dataset-info.xlsx                   # High-level tracking matrix and regulatory mapping
├── corpus_taxinomy.md                  # Corpus taxinomy of 30 documents
├── dataset.json                        # Auto-compiled master array of all 40 scenarios
├── scenarios/                          # Canonical source-of-truth scenario library
│   ├── AUTO-LONG-001.json
│   ├── AUTO-LONG-002.json
│   ├── ...
│   ├── AUTO-LAT-001.json
│   ├── ...
│   ├── AUTO-CRUISE-001.json
│   └── AUTO-SOTIF-001.json
├── scripts/                            # Dataset compilation, validation, and analysis scripts
│   ├── assertion_check.py              # Collects total assertion checkpoints
│   ├── compile_dataset.py              # Combines individual scenario files into dataset.json
│   ├── count_per_scenario.py           # Counts decomposition, requirements, and test cases per scenario
│   ├── dataset_summary.py              # Generates aggregate statistical summary across all scenarios
│   ├── test_category_count_debug.py    # Debugs raw test_category frequencies across scenarios
│   └── validate_scenarios.py           # Asserts schema, signal types, and G_trace invariants
├── results/                            # Script output reports (TXT and JSON)
└── archive/                            # Deprecated/unused artifacts
```
## Setup and installation instructions

###  Run the Dataset Scripts
```bash
cd ~/projects/self_evolving_multi_agent_swe
python/dataset/scripts/assertion_check.py
python dataset/scripts/count_per_scenario.py
python dataset/scripts/dataset_summary.py
python dataset/scripts/test_category_count_debug.py

cd ~/projects/self_evolving_multi_agent_swe/dataset/scripts
python compile_dataset.py
python validate_scenarios.py
```