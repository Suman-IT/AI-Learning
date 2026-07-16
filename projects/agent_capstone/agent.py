"""A small, local learning agent for the AI Learning workspace.

The agent is intentionally rule-based so learners can see the core ideas:
task intake, planning, tool selection, observation, memory, and response.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import deque
from dataclasses import asdict, dataclass
from statistics import mean


TOPIC_NOTES = {
    "python": "Python is a readable general-purpose language used heavily in data, automation, and AI workflows.",
    "numpy": "NumPy provides fast arrays, vectorized operations, and the numerical mindset behind machine learning tensors.",
    "pandas": "Pandas is a tabular data library for loading, cleaning, grouping, filtering, and analyzing structured datasets.",
    "machine learning": "Machine learning finds patterns in data so systems can predict, classify, or cluster new examples.",
    "statistics": "Statistics helps you summarize data, reason about uncertainty, and interpret model behavior.",
    "agent": "An agent receives a goal, plans an action, uses tools, observes results, and returns a response.",
    "llm": "A large language model predicts likely next tokens from context and can be combined with tools to build assistants.",
}


QUIZ_BANK = {
    "python": [
        "What is the difference between a list and a tuple?",
        "Why do we use functions in Python?",
        "What problem does a virtual environment solve?",
    ],
    "numpy": [
        "What is broadcasting in NumPy?",
        "Why is a NumPy array usually faster than a plain Python list for numeric work?",
        "What does the shape of an array represent?",
    ],
    "pandas": [
        "What is a DataFrame?",
        "When would you use groupby in Pandas?",
        "How do missing values affect analysis?",
    ],
}


@dataclass
class MemoryEntry:
    task: str
    tool: str
    answer_preview: str


class SimpleLearningAgent:
    """Small agent that routes learning tasks to a local tool."""

    def __init__(self, memory_size: int = 5) -> None:
        self.memory = deque(maxlen=memory_size)
        self.tools = {
            "topic_explainer": self.topic_explainer,
            "study_planner": self.study_planner,
            "quiz_builder": self.quiz_builder,
            "calculator": self.calculator,
        }

    def run(self, task: str) -> dict:
        plan = self.plan(task)
        answer = self.tools[plan["tool"]](task)
        response = {
            "task": task,
            "chosen_tool": plan["tool"],
            "reason": plan["reason"],
            "answer": answer,
            "next_steps": self.suggest_next_steps(plan["tool"], task),
            "memory_size": len(self.memory) + 1,
        }
        self.remember(task, plan["tool"], answer)
        return response

    def plan(self, task: str) -> dict:
        task_lower = task.lower()

        if any(word in task_lower for word in ["calculate", "sum", "average", "mean", "total"]):
            return {
                "tool": "calculator",
                "reason": "The task looks numeric, so the calculator tool is the best fit.",
            }
        if any(word in task_lower for word in ["quiz", "question", "test me"]):
            return {
                "tool": "quiz_builder",
                "reason": "The task asks for practice questions, so the quiz builder is the best fit.",
            }
        if any(word in task_lower for word in ["plan", "roadmap", "schedule", "learn"]):
            return {
                "tool": "study_planner",
                "reason": "The task asks for a sequence of study actions, so the study planner is the best fit.",
            }
        return {
            "tool": "topic_explainer",
            "reason": "The task looks explanatory, so the topic explainer is the best fit.",
        }

    def remember(self, task: str, tool: str, answer: str) -> None:
        preview = answer if len(answer) <= 80 else answer[:77] + "..."
        self.memory.append(MemoryEntry(task=task, tool=tool, answer_preview=preview))

    def get_memory(self) -> list[dict]:
        return [asdict(entry) for entry in self.memory]

    def topic_explainer(self, task: str) -> str:
        task_lower = task.lower()
        for keyword, explanation in TOPIC_NOTES.items():
            if keyword in task_lower:
                return explanation
        return (
            "This topic is not in the built-in knowledge map yet. Try asking about Python, NumPy, "
            "Pandas, statistics, machine learning, LLMs, or agents."
        )

    def study_planner(self, task: str) -> str:
        topic = self.extract_topic(task)
        return (
            f"Study plan for {topic}: "
            "1) read the theory carefully, "
            "2) run a small hands-on example, "
            "3) solve 3 practice questions without looking at the answer, "
            "4) explain the topic in your own words, "
            "5) build one tiny project using it."
        )

    def quiz_builder(self, task: str) -> str:
        task_lower = task.lower()
        for keyword, questions in QUIZ_BANK.items():
            if keyword in task_lower:
                numbered = [f"{index}. {question}" for index, question in enumerate(questions, start=1)]
                return "Practice quiz:\n" + "\n".join(numbered)
        return (
            "Practice quiz:\n"
            "1. What problem does this topic solve?\n"
            "2. What are its core building blocks?\n"
            "3. How would you practice it in code?"
        )

    def calculator(self, task: str) -> str:
        numbers = [float(match) for match in re.findall(r"-?\d+(?:\.\d+)?", task)]
        if not numbers:
            return "I could not find any numbers to calculate."

        task_lower = task.lower()
        if "average" in task_lower or "mean" in task_lower:
            return f"The average is {mean(numbers):.2f}."
        if "sum" in task_lower or "total" in task_lower:
            return f"The sum is {sum(numbers):.2f}."
        if "max" in task_lower:
            return f"The maximum is {max(numbers):.2f}."
        if "min" in task_lower:
            return f"The minimum is {min(numbers):.2f}."
        return (
            f"I found these numbers: {numbers}. "
            f"Sum = {sum(numbers):.2f}, Average = {mean(numbers):.2f}."
        )

    def suggest_next_steps(self, tool_name: str, task: str) -> list[str]:
        topic = self.extract_topic(task)
        if tool_name == "topic_explainer":
            return [
                f"Write your own 3-sentence explanation of {topic}.",
                f"Create one code example for {topic}.",
            ]
        if tool_name == "study_planner":
            return [
                "Turn the plan into a 7-day schedule.",
                "Pick one mini-project for the final day.",
            ]
        if tool_name == "quiz_builder":
            return [
                "Answer the questions without notes.",
                "Check which concepts you could not explain clearly.",
            ]
        return [
            "Try the same calculation with a different set of numbers.",
            "Write a small Python function that automates this calculation.",
        ]

    @staticmethod
    def extract_topic(task: str) -> str:
        cleaned = re.sub(r"\s+", " ", task.strip())
        lowered = cleaned.lower()
        for keyword in TOPIC_NOTES:
            if keyword in lowered:
                return keyword
        return cleaned if cleaned else "this topic"


def interactive_loop() -> None:
    agent = SimpleLearningAgent()
    print("Simple Learning Agent")
    print("Type a task, or use 'tools', 'history', or 'quit'.")

    while True:
        task = input("\nTask> ").strip()
        if not task:
            continue
        if task.lower() in {"quit", "exit"}:
            print("Session closed.")
            break
        if task.lower() == "tools":
            print(", ".join(agent.tools.keys()))
            continue
        if task.lower() == "history":
            print(json.dumps(agent.get_memory(), indent=2))
            continue

        result = agent.run(task)
        print(json.dumps(result, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the simple learning agent.")
    parser.add_argument("--task", help="Run a single task and exit.")
    args = parser.parse_args()

    if args.task:
        agent = SimpleLearningAgent()
        print(json.dumps(agent.run(args.task), indent=2))
        return

    interactive_loop()


if __name__ == "__main__":
    main()
