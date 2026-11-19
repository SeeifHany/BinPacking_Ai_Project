# 📦 Bin Packing Problem Solver

A Python-based AI project that solves the **Bin Packing Problem** using three optimization algorithms:

- Backtracking Search
- Genetic Algorithm (GA)
- Memetic Algorithm (MA)

## 📌 Project Overview

The Bin Packing Problem is an optimization problem where a set of items must be packed into bins with fixed capacities while minimizing the total number of bins used.

This project implements and compares three different AI search and optimization approaches to solve the problem.

## 🚀 Main Features

- Enter item sizes and bin capacity.
- Select an algorithm or compare all three algorithms.
- Visualize item distribution inside bins.
- Display the number of bins and execution time.
- Compare algorithm performance.
- Run experiments on different datasets.

## 🧠 Algorithms

### 1. Backtracking Search
Explores possible item placements and uses pruning to reduce unnecessary search.

### 2. Genetic Algorithm
Uses a population of candidate solutions and evolutionary operators:
- Selection
- Crossover
- Mutation

### 3. Memetic Algorithm
Combines Genetic Algorithm with local search to improve candidate solutions.

## 🛠️ Technologies

- Python
- Streamlit
- Matplotlib
- Pandas
- NumPy

## 📁 Project Structure

```text
BinPacking_AI_Project/
├── algorithms/
├── core/
├── tests/
├── app.py
├── experiments.py
├── visualization.py
├── test_visualization.py
├── requirements.txt
└── experiment_results.csv
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SeeifHany/BinPacking_Ai_Project.git
cd BinPacking_Ai_Project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

## 🧪 Running Experiments

To run the experiments:

```bash
python experiments.py
```

The results will be saved in `experiment_results.csv`.

## 🧑‍💻 Testing

Run the core tests:

```bash
python -m unittest discover -s tests -v
```

Run visualization tests:

```bash
python -m unittest test_visualization -v
```

## 📊 Experimental Results

The project evaluates the three algorithms using different datasets and compares:

- Number of bins used.
- Execution time.
- Solution quality.
- Optimality status.

## 🎓 Academic Project

Developed as part of the Artificial Intelligence course project (AI310 / CS361).

**Project:** Bin Packing Problem Solver using Backtracking Search, Genetic Algorithm, and Memetic Algorithm.