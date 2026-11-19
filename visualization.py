
import matplotlib.pyplot as plt


def draw_bins(bins, capacity, title="Bin Packing Solution"):
    if not bins:
        raise ValueError("No bins to display.")

    fig, ax = plt.subplots(figsize=(12, max(3, len(bins) * 1.1)))
    colors = plt.get_cmap("tab20")

    for bin_index, bin_items in enumerate(bins):
        position = 0

        for item_index, item in enumerate(bin_items):
            ax.barh(
                bin_index,
                item,
                left=position,
                height=0.6,
                color=colors(item_index % 20),
                edgecolor="black"
            )
            ax.text(
                position + item / 2,
                bin_index,
                str(item),
                ha="center",
                va="center"
            )
            position += item

        remaining = capacity - position

        if remaining > 0:
            ax.barh(
                bin_index,
                remaining,
                left=position,
                height=0.6,
                color="lightgray",
                edgecolor="black",
                hatch="//"
            )

    ax.set_xlim(0, capacity)
    ax.set_yticks(range(len(bins)))
    ax.set_yticklabels([f"Bin {i + 1}" for i in range(len(bins))])
    ax.set_xlabel("Capacity")
    ax.set_title(title)
    ax.grid(axis="x", alpha=0.2)

    plt.tight_layout()
    return fig


def plot_convergence(history, title="Fitness Over Generations"):
    if not history:
        raise ValueError("No history to display.")

    generations = [entry["generation"] for entry in history]
    fitness = [entry["best_fitness"] for entry in history]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(generations, fitness, marker=".", linewidth=2)

    ax.set_xlabel("Generation")
    ax.set_ylabel("Best Fitness")
    ax.set_title(title)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    return fig
