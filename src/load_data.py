
import csv
from pathlib import Path


def load_data():
    file_path = Path(__file__).resolve().parents[1] / "data" / "nba_teams.csv"

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data


if __name__ == "__main__":
    teams = load_data()

    print("Количество записей:", len(teams))
    print("Первая запись:")
    print(teams[0])
