## LLM Data Science Assistant Agent
An intelligent, interactive agent designed to automate and guide the end-to-end data science lifecycle. By using Qwen2.5-Coder and a Retrieval-Augmented Generation (RAG) knowledge base, this assistant provides expert-level EDA, feature engineering, and machine learning pipeline development through a user-friendly Streamlit interface

#### Project Goal
To create a "co-pilot" for data scientists that doesn't just write code, but acts as a domain expert. The goal is to allow users—from students to professionals—to upload raw datasets and interactively perform:

- Intelligent EDA: Dynamic visualizations and statistical summaries based on user-selected columns
- Custom Feature Engineering: Transform data using industry best practices retrieved via RAG
- Automated ML Pipelines: Build, tune, and evaluate models (e.g., Random Forest, XGBoost) with a single natural language prompt
- Interactive Decision Making: A GUI where users "steer" the agent by choosing methods, rather than just receiving a static output

#### Accomplishments So Far
1. Core Agentic Architecture
- Model: Integrated Qwen2.5-Coder-32B (via Hugging Face API) as the primary reasoning engine, optimized for Python generation
- Agent Framework: Successfully implemented smolagents to handle multi-step reasoning and tool execution
- Variable Injection: Solved the "sandboxed interpreter" issue by successfully passing the active Pandas DataFrame (df) into the agent's execution state

2. Interactive GUI (Streamlit)
- Data Ingestion: Built a file-uploader component that accepts CSVs and displays a real-time data preview
- Natural Language Interface: Created a command bar where users can request specific analyses (e.g., "Analyze the relationship between defaulting on loans and income to debt ratio")
- Reactive Feedback: Integrated a terminal-style "thought log" so users can see the agent's step-by-step reasoning and code execution

3. Environment & Security
- Isolated Execution: Configured a secure Python environment for the agent to run generated code without affecting the host system.
- Secret Management: Implemented environment variable handling for API tokens to ensure secure deployment

#### Technical Stack
- LLM: Qwen2.5-Coder-32B-Instruct
- Frontend: Streamlit
- Agent Logic: smolagents + LiteLLM
- Data Processing: Pandas, NumPy, Scikit-learn
- Visuals: Matplotlib, Seaborn, Plotly

#### Upcoming Milestones
- [ ] Generalized RAG Integration: Connect a ChromaDB vector store containing "Data Science Playbooks" so the agent follows professional standards for cleaning and modeling
- [ ] Interactive Toolset: Add custom tools for automated hyperparameter tuning and model comparison reports
- [ ] State Persistence: Enable the agent to "remember" previous cleaning steps across different Streamlit interactions
- [ ] Improve on the Streamlit GUI so that it acts more like a continuous chat and allowing the user to which methods to use while performing EDA, selecting columns for machine learning classification, build their own custom features, etc