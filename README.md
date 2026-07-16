# AI Learning Workspace

This folder is a self-paced roadmap that takes you from Python and data fundamentals to AI concepts and a simple agent project.

You will learn in this order:

1. Set up a clean lab with Conda and Jupyter.
2. Refresh Python basics with theory and runnable examples.
3. Learn practical data structures and algorithmic thinking.
4. Use NumPy and Pandas for numerical and tabular work.
5. Build intuition for statistics and machine learning.
6. Understand LLMs and agents.
7. Build a simple Python learning agent.

## What You Will Build

By the end of this workspace, you should be able to:

- create and manage Python environments with Conda
- use Jupyter Notebook or JupyterLab for hands-on learning
- write Python programs with confidence
- work with arrays and tables using NumPy and Pandas
- clean data, visualize it, and train a first machine learning model
- explain the difference between AI, ML, deep learning, LLMs, and agents
- run and extend a simple agent in Python without needing a paid API

## Folder Layout

```text
AI Learning/
|-- README.md
|-- environment.yml
|-- labs/
|   |-- 01_python_fundamentals.ipynb
|   |-- 02_data_structures.ipynb
|   |-- 03_numpy_pandas.ipynb
|   |-- 04_statistics_visualization.ipynb
|   |-- 05_machine_learning_basics.ipynb
|   |-- 06_agent_lab.ipynb
|   `-- data/
|       `-- customer_orders.csv
`-- projects/
    |-- __init__.py
    `-- agent_capstone/
        |-- __init__.py
        |-- README.md
        `-- agent.py
```

## How To Study This Course

Use the same pattern every time:

1. Read the theory section in this README.
2. Open the matching lab and run it line by line.
3. Change the code and see what breaks or improves.
4. Complete the practice tasks without looking at the answer first.
5. Write a short note about what you learned.

The point is not only to read. The point is to read, run, modify, and explain.

## Recommended Study Order

| Week | Focus | Main Goal | Lab |
|---|---|---|---|
| 1 | Lab setup + Python refresh | Build a working environment and refresh syntax | `labs/01_python_fundamentals.ipynb` |
| 2 | Data structures + complexity | Understand how data is organized and accessed | `labs/02_data_structures.ipynb` |
| 3 | NumPy + Pandas | Work with arrays and tables | `labs/03_numpy_pandas.ipynb` |
| 4 | Statistics + visualization | Read data and communicate patterns | `labs/04_statistics_visualization.ipynb` |
| 5 | ML foundations | Train and evaluate a first model | `labs/05_machine_learning_basics.ipynb` |
| 6 | LLMs + agents | Understand agent design and run the capstone | `labs/06_agent_lab.ipynb` and `projects/agent_capstone/` |

---

## 1. Lab Setup On Windows

This section explains the tools you will install and why they matter.

### What Is Python?

Python is a general-purpose programming language that is widely used in automation, data science, machine learning, AI engineering, and backend systems. It is popular in AI because:

- the syntax is readable
- the ecosystem is large
- most AI and data libraries support it first
- it is good for experimentation and production prototypes

### What Is A Virtual Environment?

A virtual environment is an isolated Python workspace. It lets one project use a specific version of Python and specific packages without breaking another project.

Why this matters:

- one course may need `numpy` version A while another project needs version B
- you avoid polluting the system Python installation
- debugging becomes easier because each project has a clear dependency list

### What Is Conda?

Conda is both:

- a package manager
- an environment manager

It is very useful for AI and data work because many scientific packages depend on compiled binaries. Conda makes those installations more reliable than raw `pip` for many beginners.

Use Conda when you want:

- isolated environments
- easier scientific package installation
- reproducible setups with `environment.yml`

### What Is Jupyter Notebook?

Jupyter Notebook is an interactive environment where you can mix:

- code
- text explanations
- equations
- charts
- outputs

This makes it ideal for learning, experimenting, data analysis, and teaching.

### What Is JupyterLab?

JupyterLab is the more modern interface around notebooks. Think of it as a workspace where you can open:

- notebooks
- scripts
- terminals
- file browsers
- outputs side by side

If you are unsure which to use, start with JupyterLab.

### What Is NumPy?

NumPy is the base numerical computing library in Python.

It gives you:

- fast arrays
- vectorized operations
- linear algebra building blocks
- the mental model behind tensors used in AI frameworks

### What Is Pandas?

Pandas is the main Python library for tabular data analysis.

It gives you:

- tables called DataFrames
- filtering, sorting, grouping, merging
- missing value handling
- CSV and Excel style workflows in code

### Why Conda Instead Of Only pip?

`pip` is excellent and important, but for a beginner AI lab on Windows, Conda is a safer default because:

- it manages environments well
- it handles compiled scientific packages more smoothly
- it gives you one environment file for the whole lab

You will still see `pip` later. In practice, many AI engineers use both:

- Conda for environment and core scientific stack
- `pip` for packages that are not available in Conda

## Install Miniconda

Miniconda is a smaller installation than Anaconda and is a good default.

1. Open your browser and download Miniconda for Windows from the official Conda/Anaconda site.
2. Install it with default options unless your organization requires something else.
3. After install, open either:
   - Anaconda Prompt
   - PowerShell
4. If using PowerShell for the first time with Conda, run:

```powershell
conda init powershell
```

5. Close the terminal and open it again so the shell profile reloads.

## Create The Course Environment

From inside `d:\AI Learning`, run:

```powershell
conda env create -f environment.yml
conda activate ai-learning-lab
python -m ipykernel install --user --name ai-learning-lab --display-name "Python (ai-learning-lab)"
```

What these commands do:

- `conda env create -f environment.yml` creates the environment from the file in this folder
- `conda activate ai-learning-lab` switches your terminal into that environment
- `python -m ipykernel install ...` makes the environment selectable as a notebook kernel

## Launch Jupyter

After activation:

```powershell
jupyter lab
```

If you prefer classic Notebook:

```powershell
jupyter notebook
```

## How A Notebook Works

A notebook is made of cells.

- Markdown cell: used for text, notes, headings, explanations
- Code cell: used to run Python

Important actions:

- `Shift + Enter`: run current cell
- restart kernel: clears all in-memory variables
- run all: executes cells from top to bottom
- save: stores the notebook file itself, not just the current output

Why kernel management matters:

- if your kernel points to the wrong environment, imports fail
- if you change package installs, you may need to restart the kernel
- if a variable was created in an old run, it may still exist until restart

## Common Setup Problems And Fixes

### Problem: `conda` is not recognized

Cause:

- Conda is not installed, or the shell was not initialized.

Fix:

- install Miniconda
- run `conda init powershell`
- reopen PowerShell

### Problem: package installed but notebook cannot import it

Cause:

- the notebook kernel is using a different Python environment

Fix:

- activate the environment first
- run the `ipykernel install` command
- in Jupyter, switch to `Python (ai-learning-lab)`

### Problem: `ModuleNotFoundError`

Cause:

- package not installed in the active environment

Fix:

```powershell
conda activate ai-learning-lab
conda list
```

If the package is missing:

```powershell
conda install numpy pandas matplotlib seaborn scikit-learn
```

### Problem: notebook behaves strangely after many edits

Cause:

- stale variables in memory

Fix:

- restart kernel
- run all cells from the top

## Setup Checklist

Before moving to Python basics, confirm:

- Conda is installed
- the `ai-learning-lab` environment exists
- JupyterLab starts
- the notebook kernel shows `Python (ai-learning-lab)`
- you can open files inside the `labs/` folder

---

## 2. Python Fundamentals Refresher

Python is built around a few core ideas:

- values have types
- variables reference values
- control flow decides which code runs
- functions group behavior
- modules organize code
- exceptions let programs signal and handle errors

### Variables, Data Types, And Operators

A variable is a name that points to a value.

```python
name = "Suman"
age = 25
height = 172.5
is_learning_ai = True
```

Common built-in data types:

- `int`: whole numbers
- `float`: decimal numbers
- `str`: text
- `bool`: `True` or `False`
- `NoneType`: absence of a value

Operators let you combine values:

```python
score = 80 + 15
ratio = 10 / 2
remainder = 10 % 3
power = 2 ** 3
```

Theory:

- `=` means assignment, not mathematical equality
- Python is dynamically typed, which means you do not declare types before assigning
- dynamic typing is flexible, but you must still reason carefully about what each variable contains

### Strings

Strings store text.

```python
topic = "python for ai"
print(topic.upper())
print(topic.title())
print(topic.replace("ai", "agents"))
```

Useful concepts:

- indexing: get one character
- slicing: get part of a string
- methods: built-in text operations
- f-strings: readable formatted output

```python
language = "Python"
version = 3.11
print(f"We are using {language} {version}.")
```

### Lists, Tuples, Sets, Dictionaries

These are the main built-in data containers.

#### List

Ordered and mutable.

```python
topics = ["python", "numpy", "pandas"]
topics.append("machine learning")
```

Use a list when order matters and values may change.

#### Tuple

Ordered and immutable.

```python
coordinates = (10, 20)
```

Use a tuple for fixed records that should not change often.

#### Set

Unordered collection of unique values.

```python
unique_regions = {"north", "south", "north"}
```

Use a set for membership tests and uniqueness.

#### Dictionary

Stores key-value pairs.

```python
student = {"name": "Asha", "track": "AI", "progress": 40}
```

Use a dictionary when you want labeled access to data.

### Conditions

Conditions let programs choose behavior.

```python
score = 78

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"
```

Theory:

- control flow is how a program makes decisions
- `if`, `elif`, and `else` create branches
- clean branching improves readability and reduces bugs

### Loops

Loops repeat work.

```python
for topic in ["python", "numpy", "pandas"]:
    print(topic)
```

```python
count = 0
while count < 3:
    print(count)
    count += 1
```

Use:

- `for` when iterating over a collection
- `while` when repeating until a condition changes

### Comprehensions

Comprehensions are a compact way to build collections.

```python
squares = [number * number for number in range(6)]
even_squares = [number * number for number in range(10) if number % 2 == 0]
```

Theory:

- comprehensions are powerful but should stay readable
- if a comprehension becomes too complex, use a normal loop

### Functions

Functions package logic into reusable units.

```python
def calculate_total(price, quantity, discount=0.0):
    subtotal = price * quantity
    return subtotal * (1 - discount)
```

Ideas to understand:

- parameters are inputs
- return value is the output
- local variables exist only inside the function
- functions make code reusable and testable

### Scope

Scope answers: where is a variable visible?

```python
course_name = "AI Learning"

def show_course():
    message = f"Welcome to {course_name}"
    return message
```

- `course_name` is global to the file
- `message` exists only inside the function

### Modules, Imports, And Packages

A module is a Python file.

```python
import math
print(math.sqrt(16))
```

A package is a folder of related modules.

Why this matters:

- AI codebases are too large for a single file
- imports let you separate logic cleanly
- readable structure is part of good engineering

### File Handling

Programs often need to read and write files.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Python practice notes")
```

The `with` block is important because it closes the file safely.

### Exceptions

Exceptions are Python's error signaling system.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("You cannot divide by zero.")
```

Theory:

- exceptions separate normal logic from error handling
- good programs fail clearly and safely
- do not hide errors silently unless you are very sure

### Debugging Basics

Start simple:

- read the error message fully
- locate the exact line
- print intermediate values
- test smaller pieces
- change one thing at a time

Useful helper:

```python
print(type(my_value), my_value)
```

### OOP Basics

Object-oriented programming groups data and behavior together.

```python
class Learner:
    def __init__(self, name, track):
        self.name = name
        self.track = track

    def introduce(self):
        return f"I am {self.name} and I am studying {self.track}."
```

For AI learning, you do not need advanced OOP at first. You mainly need to understand:

- objects store state
- methods are functions attached to objects
- classes help organize larger systems

### Practice Prompts

Try these before moving on:

1. Write a function that takes marks from three subjects and returns the average.
2. Create a list of topics you want to study and print them with numbering.
3. Build a dictionary for a student profile and update one field.
4. Write a loop that prints only even numbers from 1 to 20.
5. Create a class called `Course` with a method that describes the course.

### Run Now

Open:

- `labs/01_python_fundamentals.ipynb`

Checkpoint before moving on:

- you can write variables, loops, functions, and dictionaries without copying
- you understand how imports, files, and exceptions work

---

## 3. Practical Data Structures And Algorithmic Thinking

Data structures decide how data is stored, accessed, and updated.

Why this matters before AI:

- AI pipelines move a lot of data
- preprocessing requires efficient storage and lookup
- agent systems often keep tool registries, histories, and state structures

### Time Complexity Intuition

Time complexity describes how work grows as input grows.

You do not need heavy math here. You need intuition.

- `O(1)`: constant time, work stays about the same
- `O(n)`: linear time, work grows with input size
- `O(log n)`: growth is slower than linear, often seen in efficient search structures

Examples:

- list index lookup is usually `O(1)`
- list membership search is usually `O(n)`
- set and dictionary key lookup is usually close to `O(1)` on average

### Stack

A stack follows last in, first out.

Use cases:

- undo history
- function call stacks
- expression parsing

Python version:

```python
stack = []
stack.append("first")
stack.append("second")
last_item = stack.pop()
```

### Queue

A queue follows first in, first out.

Use cases:

- task processing
- scheduling
- message handling

Python version:

```python
from collections import deque

queue = deque(["task-1", "task-2"])
queue.append("task-3")
next_task = queue.popleft()
```

### Hash Map

A hash map is called a dictionary in Python.

Why it matters:

- fast lookup by key
- common in configuration, metadata, caches, tool registries

### Tree

A tree is a hierarchical structure.

Examples:

- file systems
- decision trees
- parse trees

In Python, a simple tree is often represented with nested dictionaries or class objects.

### Graph

A graph represents relationships between connected items.

Examples:

- social networks
- road maps
- workflow dependencies
- knowledge graphs

A simple graph can be stored as an adjacency list:

```python
graph = {
    "python": ["numpy", "pandas"],
    "numpy": ["machine learning"],
    "pandas": ["machine learning"],
}
```

### Algorithmic Thinking

Algorithmic thinking means:

- break a problem into steps
- choose the right data structure
- reason about input, output, and constraints
- prefer clarity before cleverness

### Practical Prompts

1. Use a dictionary to count topic frequency in a list.
2. Use a set to remove duplicates from a list of course names.
3. Implement a queue for a batch of learning tasks.
4. Represent course prerequisites as a graph.
5. Compare membership lookup in a list versus a set.

### Run Now

Open:

- `labs/02_data_structures.ipynb`

Checkpoint before moving on:

- you know when to use list, set, dict, stack, and queue
- you can explain why complexity affects performance

---

## 4. Numerical And Data Analysis Foundations

This is where Python becomes a data tool instead of only a scripting language.

### NumPy Theory

NumPy gives you arrays. Arrays are like lists, but optimized for numerical work.

Key ideas:

- arrays have shape
- arrays have a consistent data type
- operations can be vectorized
- vectorization often removes explicit Python loops

Why this matters:

- ML models operate on numeric arrays
- tensors in deep learning are conceptually an extension of array thinking

Example:

```python
import numpy as np

sales = np.array([10, 12, 15, 20])
print(sales.mean())
print(sales * 2)
```

### Array Shape

Shape tells you the dimensions of the array.

- `(4,)` means one-dimensional with four values
- `(3, 2)` means three rows and two columns

### Broadcasting

Broadcasting lets NumPy apply operations across arrays of compatible shapes without writing loops.

```python
prices = np.array([100, 200, 300])
discount = 0.10
final_prices = prices * (1 - discount)
```

### Pandas Theory

Pandas is for structured tabular data.

Two main objects:

- `Series`: one labeled column
- `DataFrame`: a table with rows and columns

Typical workflow:

1. load data
2. inspect columns
3. clean missing or messy values
4. filter rows
5. create new columns
6. group and summarize

### Common Pandas Tasks

```python
import pandas as pd

df = pd.read_csv("labs/data/customer_orders.csv")
print(df.head())
print(df.info())
print(df["region"].value_counts())
```

Useful operations:

- `head()`
- `info()`
- `describe()`
- filtering with boolean conditions
- `groupby()`
- `sort_values()`
- `fillna()`
- `dropna()`
- `merge()`

### Why Tabular Thinking Matters Before ML

Most early machine learning begins with rows and columns:

- each row is an observation
- each column is a feature
- one column may become the target label

If you cannot inspect and clean a table, machine learning becomes guesswork.

### Run Now

Open:

- `labs/03_numpy_pandas.ipynb`

Checkpoint before moving on:

- you can explain arrays versus DataFrames
- you can load CSV data and create summaries

---

## 5. Applied Math And Statistics For AI

You do not need advanced proofs to start AI. You do need good intuition.

### Scalars, Vectors, Matrices, Tensors

- scalar: one number
- vector: a list of numbers
- matrix: a 2D table of numbers
- tensor: a more general multi-dimensional numerical container

In practice:

- a person's age can be a scalar
- one sample with many features can be a vector
- a batch of rows can be a matrix
- an image batch can be a tensor

### Mean, Median, Variance, Standard Deviation

- mean: average
- median: middle value after sorting
- variance: how spread out values are
- standard deviation: the square root of variance, easier to interpret in original units

Why these matter:

- they summarize data
- they help detect unusual values
- they shape how you reason about model behavior

### Probability Basics

Probability helps you reason under uncertainty.

Useful ideas:

- event: something that may happen
- likelihood: how probable it is
- sampling: taking a subset to estimate a larger population
- distribution: how values are spread

### Correlation Versus Causation

Correlation means two variables move together.

Causation means one variable actually influences the other.

In data work:

- correlated values may still be misleading
- you must avoid claiming cause without stronger evidence

### Optimization Intuition

Training a model is often an optimization problem.

We ask:

- what is the error?
- how can parameters change to reduce that error?

The gradient is the direction of steepest change. Gradient-based learning uses that idea to improve model parameters step by step.

You do not need the full calculus first. You need the mental model:

- model makes prediction
- prediction is compared with truth
- error is measured
- parameters are updated to reduce error

### Run Now

Open:

- `labs/04_statistics_visualization.ipynb`

Checkpoint before moving on:

- you can compute and interpret basic descriptive statistics
- you can explain why distributions and variation matter

---

## 6. AI And Machine Learning Foundations

### AI, ML, Deep Learning, And Generative AI

These terms are related but not identical.

- Artificial Intelligence: broad goal of making systems perform tasks that seem intelligent
- Machine Learning: systems learn patterns from data
- Deep Learning: machine learning using layered neural networks
- Generative AI: models that generate new content such as text, code, audio, or images

### Supervised Learning

The model learns from labeled examples.

Examples:

- spam or not spam
- house price prediction
- loan default prediction

### Unsupervised Learning

The model finds structure without labeled targets.

Examples:

- clustering customers
- dimensionality reduction

### Reinforcement Learning

An agent learns by taking actions and receiving rewards or penalties.

Examples:

- game playing
- robotics
- adaptive control

### Train, Validation, Test Split

You should not evaluate a model only on the data it already saw.

- training set: used to fit the model
- validation set: used to tune decisions
- test set: used to estimate final generalization performance

### Features And Labels

- features: input variables
- label or target: output the model predicts

Example:

- features: study hours, attendance, assignment score
- label: pass or fail

### Overfitting And Underfitting

- underfitting: model is too simple and misses patterns
- overfitting: model memorizes training data and fails on new data

Good ML work balances fit and generalization.

### Evaluation Metrics

Common classification metrics:

- accuracy
- precision
- recall
- F1 score

Common regression metrics:

- MAE
- MSE
- RMSE
- R-squared

### Scikit-learn Workflow

The standard beginner workflow:

1. load dataset
2. split train and test
3. choose model
4. fit model
5. predict
6. evaluate

### Neural Network Intuition

A neural network is a function approximator made of layers.

You can think of it as:

- inputs go in
- weighted transformations happen
- nonlinear activation helps learn complex patterns
- output is compared to truth
- weights are updated based on error

You do not need to train deep networks before understanding the workflow above.

### Run Now

Open:

- `labs/05_machine_learning_basics.ipynb`

Checkpoint before moving on:

- you can explain feature, label, split, fit, and evaluate
- you have trained at least one simple model yourself

---

## 7. LLM And Agent Foundations

### What Is An LLM?

A large language model predicts likely next tokens based on prior context and training patterns. It is powerful, but it is not a magical reasoning oracle.

What it is good at:

- drafting text
- summarizing
- transforming structure
- code assistance
- question answering with good context

What it can still fail at:

- factual accuracy
- long reasoning chains
- hidden assumptions
- outdated or missing knowledge

### Important LLM Concepts

#### Prompt

The instructions and context you provide.

#### Context Window

The amount of text the model can consider at once.

#### Tool Use

The model can call external functions or systems to do work it cannot do from text alone.

#### Memory

A system may store prior conversation or notes so later responses use it.

#### Retrieval

A system may search documents or databases and feed the results into the model.

#### Planning

An agent may break a task into steps before acting.

### What Makes Software An Agent?

An agent is not just a chatbot. An agent usually has:

- a goal
- a planning step
- tool access
- some state or memory
- an observation loop

Simple mental model:

1. receive task
2. decide what to do
3. choose a tool or action
4. observe the result
5. respond or continue

### Agent Risks And Limits

- hallucination: false but confident output
- prompt injection: malicious instructions inside external content
- latency: more tools and steps mean slower execution
- cost: API-based systems may become expensive
- safety: agents that can act need guardrails

Good engineering means limiting scope, checking outputs, and making behavior observable.

---

## 8. Final Capstone: Simple Python Agent

Your capstone project lives in:

- `projects/agent_capstone/agent.py`

This agent is intentionally simple and provider-agnostic. It does not need an API key.

### What It Demonstrates

- task intake
- simple planning
- tool selection
- memory of recent interactions
- structured responses

### How To Run It

From `d:\AI Learning`:

```powershell
python .\projects\agent_capstone\agent.py
```

Or run a single task:

```powershell
python .\projects\agent_capstone\agent.py --task "Create a study plan for pandas"
```

### Why Start With A Rule-Based Agent?

Because it teaches the architecture without hiding the logic inside a remote model.

You first learn:

- what a tool is
- how an agent chooses a tool
- how results are packaged
- how memory is stored

Only after understanding that should you add a real LLM.

### Optional Future Extension

Later, once your fundamentals are strong, you can extend the agent by:

- adding API-based LLM calls
- adding retrieval from your own notes
- adding file analysis tools
- adding a web search tool

That is an extension, not a prerequisite for learning the basics.

### Run Now

Open:

- `labs/06_agent_lab.ipynb`
- `projects/agent_capstone/README.md`

Checkpoint before finishing:

- you can explain the agent loop
- you can run the local agent and read its structured response
- you understand why tool use and memory matter

---

## 9. Lab Index

Use these labs in order:

1. `labs/01_python_fundamentals.ipynb`
2. `labs/02_data_structures.ipynb`
3. `labs/03_numpy_pandas.ipynb`
4. `labs/04_statistics_visualization.ipynb`
5. `labs/05_machine_learning_basics.ipynb`
6. `labs/06_agent_lab.ipynb`

## 10. Mini Revision Checklist

Use this quick checklist after each module:

- Can I explain the idea in my own words?
- Can I run the example without copying blindly?
- Can I change the input and predict the output?
- Can I solve one small variation by myself?
- Can I explain why this topic matters in AI?

## 11. Next Steps After This Workspace

Once you complete this course, a strong next sequence would be:

1. deeper Python practice with projects
2. SQL and databases
3. advanced Pandas and feature engineering
4. machine learning projects with real datasets
5. deep learning with PyTorch or TensorFlow
6. prompt engineering, RAG, and production agent design
7. evaluation, observability, and safety for AI systems

## Final Advice

Do not rush into AI tooling without fundamentals.

Strong AI engineers are usually good at:

- Python
- data handling
- debugging
- experiment design
- clear thinking about systems

If you build those habits here, the advanced AI material will feel much easier later.
