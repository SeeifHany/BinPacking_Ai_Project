
import streamlit as st
import pandas as pd
import math
import matplotlib.pyplot as plt

from algorithms.backtracking import solve_backtracking
from algorithms.genetic import solve_genetic
from algorithms.memetic import solve_memetic
from core.problem import validate_solution
from visualization import draw_bins, plot_convergence

st.set_page_config(
    page_title="Bin Packing AI Solver",
    page_icon="📦",
    layout="wide"
)

st.title("Bin Packing Problem Solver")
st.write(
    "Solve the Bin Packing Problem using "
    "Backtracking Search, Genetic Algorithm, and Memetic Algorithm."
)

# Problem Configuration
st.sidebar.header("Problem Configuration")

items_input = st.sidebar.text_input(
    "Item sizes (comma separated)",
    "4, 3, 5, 4, 1, 2, 4"
)

capacity = st.sidebar.number_input(
    "Bin Capacity",
    min_value=1.0,
    value=8.0,
    step=1.0
)

algorithm = st.sidebar.selectbox(
    "Choose Algorithm",
    [
        "Backtracking",
        "Genetic Algorithm",
        "Memetic Algorithm",
        "Compare All"
    ]
)

# Algorithm Parameters
population_size = 100
generations = 200
mutation_rate = 0.1
crossover_rate = 0.8
local_search_iterations = 20

if algorithm in ["Genetic Algorithm", "Memetic Algorithm", "Compare All"]:

    st.sidebar.subheader("Algorithm Parameters")

    population_size = st.sidebar.number_input(
        "Population Size",
        min_value=10,
        max_value=200,
        value=100,
        step=10
    )

    generations = st.sidebar.number_input(
        "Generations",
        min_value=10,
        max_value=500,
        value=200,
        step=10
    )

    mutation_rate = st.sidebar.number_input(
        "Mutation Rate",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.05
    )

    crossover_rate = st.sidebar.number_input(
        "Crossover Rate",
        min_value=0.0,
        max_value=1.0,
        value=0.8,
        step=0.05
    )

    if algorithm in ["Memetic Algorithm", "Compare All"]:
        local_search_iterations = st.sidebar.number_input(
            "Local Search Iterations",
            min_value=1,
            max_value=100,
            value=20,
            step=1
        )



def run_algorithm(name, items, capacity):

    if name == "Backtracking":
        return solve_backtracking(items, capacity)

    if name == "Genetic Algorithm":
        return solve_genetic(
            items,
            capacity,
            population_size=population_size,
            generations=generations,
            crossover_rate=crossover_rate,
            mutation_rate=mutation_rate
        )

    if name == "Memetic Algorithm":
        return solve_memetic(
            items,
            capacity,
            population_size=population_size,
            generations=generations,
            crossover_rate=crossover_rate,
            mutation_rate=mutation_rate,
            local_search_iterations=local_search_iterations
        )


# Solve Problem
if st.sidebar.button("Solve Problem", type="primary"):

    try:
        items = [
            float(value.strip())
            for value in items_input.split(",")
            if value.strip()
        ]

        if not items:
            st.error("Please enter at least one item.")
            st.stop()

        if any(not math.isfinite(item) or item <= 0 for item in items):
            st.error("All item sizes must be positive finite numbers.")
            st.stop()

        if any(item > capacity for item in items):
            st.error("An item cannot be larger than the bin capacity.")
            st.stop()

        st.header("Results")

        algorithms = (
            ["Backtracking", "Genetic Algorithm", "Memetic Algorithm"]
            if algorithm == "Compare All"
            else [algorithm]
        )

        results = {}

        for name in algorithms:
            with st.spinner(f"Running {name}..."):
                results[name] = run_algorithm(name, items, capacity)

            is_valid, message = validate_solution(
                items,
                capacity,
                results[name]["solution"]
            )

            if not is_valid:
                st.error(f"{name} returned an invalid solution: {message}")
                st.stop()

        # Display Results
        for name, result in results.items():

            st.subheader(name)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Number of Bins",
                result["number_of_bins"]
            )

            col2.metric(
                "Execution Time",
                f'{result["execution_time"]:.6f} sec'
            )

            col3.metric(
                "Optimality Proven",
                "Yes" if result.get("optimal", False) else "No"
            )

            st.write("### Bin Distribution")

            for index, bin_items in enumerate(result["solution"], start=1):
                st.write(
                    f"**Bin {index}:** {bin_items} "
                    f"| Used: {sum(bin_items):g} / {capacity:g}"
                )

            fig = draw_bins(
                result["solution"],
                capacity,
                title=f"{name} - Bin Distribution"
            )

            st.pyplot(fig)
            plt.close(fig)

            # Performance Across Generations
            if name in ["Genetic Algorithm", "Memetic Algorithm"]:

                if result.get("history"):

                    st.write(f"### {name} - Performance Across Generations")

                    convergence_fig = plot_convergence(
                        result["history"],
                        title=f"{name} - Fitness Convergence"
                    )

                    st.pyplot(convergence_fig)
                    plt.close(convergence_fig)

            st.divider()


        # Compare Algorithms
        if len(results) > 1:

            st.header("Algorithm Comparison")

            comparison_data = []

            for name, result in results.items():
                comparison_data.append({
                    "Algorithm": name,
                    "Number of Bins": result["number_of_bins"],
                    "Execution Time (sec)": result["execution_time"],
                    "Optimality Proven": (
                        "Yes" if result.get("optimal", False) else "No"
                    )
                })

            comparison_df = pd.DataFrame(comparison_data)

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

    except (ValueError, TypeError) as error:
        st.error(f"Invalid input: {error}")

    except Exception as error:
        st.error(f"An unexpected error occurred: {error}")
