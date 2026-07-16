# Agent Capstone

This project is the last stage of the workspace. It gives you a simple local agent that works without an API key.

## Why This Project Exists

Before using a real LLM, it helps to understand the structure of an agent:

- input arrives
- the system plans
- one tool is chosen
- the result is observed
- a response is returned
- short memory is stored

This project makes that architecture visible.

## Files

- `agent.py`: the local agent you can run and extend

## Run The Agent

From the repository root:

```powershell
python .\projects\agent_capstone\agent.py
```

Single-task mode:

```powershell
python .\projects\agent_capstone\agent.py --task "Quiz me on numpy"
```

## What The Agent Can Do

The default tools are intentionally simple:

- `topic_explainer`: explain a learning topic
- `study_planner`: create a short learning plan
- `quiz_builder`: generate practice questions
- `calculator`: perform a few numeric tasks

## How To Extend It

Good next exercises:

1. add a file-reading tool
2. add a flashcard generator
3. store memory in a JSON file
4. replace the rule-based planner with a real LLM later

## Optional Real LLM Extension

Do this only after the local version makes sense to you.

If you later decide to use a hosted LLM provider, keep the same architecture:

- planner
- tool registry
- memory
- response formatter

Only the planning or explanation layer needs to change. The system design stays useful.
