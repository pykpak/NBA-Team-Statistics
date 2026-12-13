import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from load_data import load_data


def number(row, column):
    return float(row[column])


def count_rows(data):
    return len(data)


def average_wins(data):
    wins = [number(row, "ADV.W") for row in data]
    return sum(wins) / len(wins)

def best_team(data):
    team_wins = {}

    for row in data:
        team = row["ADV.Tm"]
        wins = number(row, "ADV.W")

        if team not in team_wins:
            team_wins[team] = []

        team_wins[team].append(wins)

    averages = {}

    for team in team_wins:
        averages[team] = sum(team_wins[team]) / len(team_wins[team])

    best = max(averages, key=averages.get)

    return best, averages[best]


def season_statistics(data):
    seasons = {}

    for row in data:
        season = row["ADV.Season"]
        win_rate = number(row, "ADV.W.L.")

        if season not in seasons:
            seasons[season] = []

        seasons[season].append(win_rate)

    season_averages = {}

    for season in seasons:
        season_averages[season] = (
            sum(seasons[season]) / len(seasons[season])
        )

    return season_averages


def compare_playoffs(data):
    playoff_wins = []
    no_playoff_wins = []

    for row in data:
        wins = number(row, "ADV.W")

        if row["ADV.playoffs"].strip().upper() == "TRUE":
            playoff_wins.append(wins)
        else:
            no_playoff_wins.append(wins)

    playoff_average = sum(playoff_wins) / len(playoff_wins)
    no_playoff_average = sum(no_playoff_wins) / len(no_playoff_wins)

    return playoff_average, no_playoff_average


def net_rating(data):
    ratings = []

    for row in data:
        offense = number(row, "ADV.ORtg")
        defense = number(row, "ADV.DRtg")

        rating = offense - defense

        ratings.append(rating)

    return sum(ratings) / len(ratings)


def main():
    data = load_data()

    numpy_analysis(data)
    create_charts(data)

    total_rows = count_rows(data)
    average = average_wins(data)

    team, team_average = best_team(data)

    seasons = season_statistics(data)

    playoff, no_playoff = compare_playoffs(data)

    rating = net_rating(data)

    output = []

    output.append(f"Количество записей: {total_rows}")
    output.append(f"Среднее количество побед: {average:.2f}")

    output.append(
        f"Самая успешная команда: {team}, "
        f"среднее количество побед: {team_average:.2f}"
    )

    output.append("Средний процент побед по сезонам:")

    for season in sorted(seasons):
        output.append(
            f"{season}: {seasons[season]:.3f}"
        )

    output.append(
        f"Среднее количество побед команд, вышедших в плей-офф: {playoff:.2f}"
    )

    output.append(
        f"Среднее количество побед команд, не вышедших в плей-офф: {no_playoff:.2f}"
    )

    output.append(
        f"Средний Net Rating команд: {rating:.2f}"
    )

    result_path = Path(__file__).resolve().parents[1] / "results" / "answers.txt"

    result_path.parent.mkdir(parents=True, exist_ok=True)

    with open(result_path, "w", encoding="utf-8") as file:
        file.write("\n".join(output))

    for line in output:
        print(line)


#NUMPY функции
def numpy_analysis(data):
    wins = np.array([
        number(row, "ADV.W") for row in data
    ])

    print("\n--- NumPy ---")

    print("Размер массива:", wins.shape)
    print("Среднее количество побед:", wins.mean())
    print("Максимальное количество побед:", wins.max())

    above_average = wins[wins > wins.mean()]

    print("Количество значений выше среднего:", len(above_average))

    points = np.array([
        number(row, "TM.PTS") for row in data
    ])

    opponent_points = np.array([
        number(row, "OPP.PTS") for row in data
    ])

    table = np.column_stack((points, opponent_points))

    print("Размер таблицы:", table.shape)
    print("Первые три строки:")
    print(table[:3, :2])


def create_charts(data):
    charts_path = Path(__file__).resolve().parents[1] / "charts"
    charts_path.mkdir(parents=True, exist_ok=True)

    # График 1. Средний процент побед по сезонам
    seasons = season_statistics(data)

    season_names = sorted(
        seasons.keys(),
        key=lambda season: int(season.split("-")[0])
    )

    season_values = [seasons[season] * 100 for season in season_names]

    fig, ax = plt.subplots(figsize=(14, 6))

    ax.plot(season_names, season_values, marker="o")

    ax.set_title("Средний процент побед по сезонам NBA")
    ax.set_xlabel("Сезон")
    ax.set_ylabel("Средний процент побед, %")

    ax.set_ylim(45, 55)
    ax.set_yticks(range(45, 56, 1))

    ax.tick_params(axis="x", rotation=45)
    plt.setp(ax.get_xticklabels(), ha='right')
    fig.tight_layout()

    fig.savefig(charts_path / "by_season.png", dpi=160)
    plt.close(fig)

    # График 2. Среднее количество побед по командам
    team_wins = {}

    for row in data:
        team = row["ADV.Tm"]
        wins = number(row, "ADV.W")

        if team not in team_wins:
            team_wins[team] = []

        team_wins[team].append(wins)

    team_averages = {}

    for team in team_wins:
        team_averages[team] = (
            sum(team_wins[team]) / len(team_wins[team])
        )

    top_teams = sorted(
        team_averages.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    names = [item[0] for item in top_teams]
    values = [item[1] for item in top_teams]

    fig, ax = plt.subplots()

    ax.bar(names, values)

    ax.set_title("Топ-10 команд по среднему количеству побед")
    ax.set_xlabel("Команда")
    ax.set_ylabel("Среднее количество побед")
    ax.set_ylim(bottom=0)

    fig.tight_layout()
    fig.savefig(charts_path / "by_category.png", dpi=160)
    plt.close(fig)

    # График 3. Распределение процента побед
    win_rates = [
        number(row, "ADV.W.L.") * 100 for row in data
    ]

    fig, ax = plt.subplots()

    ax.hist(win_rates, bins=15)

    ax.set_title("Распределение процента побед команд")
    ax.set_xlabel("Процент побед")
    ax.set_ylabel("Количество записей")

    fig.tight_layout()
    fig.savefig(charts_path / "histogram.png", dpi=160)
    plt.close(fig)

    # График 4. Связь эффективности нападения и процента побед
    ratings = [
        number(row, "ADV.ORtg") for row in data
    ]

    fig, ax = plt.subplots()

    ax.scatter(ratings, win_rates, alpha=0.5)

    ax.set_title("Эффективность нападения и процент побед")
    ax.set_xlabel("Эффективность нападения (ORtg)")
    ax.set_ylabel("Процент побед")

    fig.tight_layout()
    fig.savefig(charts_path / "scatter.png", dpi=160)
    plt.close(fig)

    print("\nВсе четыре графика сохранены в папке charts.")


if __name__ == "__main__":
    main()