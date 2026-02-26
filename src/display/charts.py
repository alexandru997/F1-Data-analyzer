import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def plot_team_evolution(df: pd.DataFrame, team_name: str) -> None:
    fig, ax = plt.subplots(figsize=(14, 6))

    ax.bar(df["year"], df["total_points"], color="#e8002d", alpha=0.6, label="Total points")
    ax.plot(df["year"], df["moving_avg"], color="white", linewidth=2, marker="o", markersize=4,
            label="3-year moving avg")

    ax.set_facecolor("#1a1a2e")
    fig.patch.set_facecolor("#1a1a2e")
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    ax.title.set_color("white")
    ax.spines["bottom"].set_color("#444")
    ax.spines["left"].set_color("#444")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(5))
    ax.set_xlabel("Season", fontsize=12)
    ax.set_ylabel("Points", fontsize=12)
    ax.set_title(f"{team_name} — Points per Season", fontsize=16, fontweight="bold")
    ax.legend(facecolor="#16213e", edgecolor="#444", labelcolor="white")

    plt.tight_layout()
    plt.show()


def plot_top_winners(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(12, 7))

    colors = ["#e8002d" if i == 0 else "#ff6b6b" if i < 3 else "#c0392b" for i in range(len(df))]
    bars = ax.barh(df["driver"], df["wins"], color=colors)

    for bar, val in zip(bars, df["wins"]):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                str(val), va="center", color="white", fontsize=11)

    ax.set_facecolor("#1a1a2e")
    fig.patch.set_facecolor("#1a1a2e")
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    ax.title.set_color("white")
    ax.spines["bottom"].set_color("#444")
    ax.spines["left"].set_color("#444")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.invert_yaxis()
    ax.set_xlabel("Wins", fontsize=12)
    ax.set_title("Top 10 Drivers All-Time by Wins", fontsize=16, fontweight="bold")

    plt.tight_layout()
    plt.show()


def plot_head_to_head(stats1: dict, stats2: dict) -> None:
    metrics = ["wins", "total_points", "ppr"]
    labels = ["Wins", "Total Points", "Pts/Race"]
    driver1 = stats1.get("driver", "Driver 1")
    driver2 = stats2.get("driver", "Driver 2")

    vals1 = [stats1.get(m, 0) for m in metrics]
    vals2 = [stats2.get(m, 0) for m in metrics]

    x = range(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([i - width / 2 for i in x], vals1, width, label=driver1, color="#e8002d", alpha=0.85)
    ax.bar([i + width / 2 for i in x], vals2, width, label=driver2, color="#ff6b35", alpha=0.85)

    ax.set_facecolor("#1a1a2e")
    fig.patch.set_facecolor("#1a1a2e")
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    ax.title.set_color("white")
    ax.spines["bottom"].set_color("#444")
    ax.spines["left"].set_color("#444")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, color="white")
    ax.set_title(f"{driver1} vs {driver2} — {stats1.get('year', '')}", fontsize=16, fontweight="bold")
    ax.legend(facecolor="#16213e", edgecolor="#444", labelcolor="white")

    plt.tight_layout()
    plt.show()
