import yaml
import pandas as pd


with open("configs/rubric.yaml") as f:
    rubric = yaml.safe_load(f)

weights = {
    key: value["weight"]
    for key, value in rubric["criteria"].items()
}


def weighted_score(criteria, answer):

    score = 0

    for criterion, weight in weights.items():

        score += criteria[criterion][answer] * weight

    return round(score / 100, 2)


def create_report(results):

    rows = []

    wins_a = 0

    wins_b = 0

    ties = 0

    average_score_a = 0

    average_score_b = 0

    for result in results:

        winner = result["winner"]

        if winner == "A":
            wins_a += 1

        elif winner == "B":
            wins_b += 1

        else:
            ties += 1

        score_a = weighted_score(
            result["criteria"],
            "A"
        )

        score_b = weighted_score(
            result["criteria"],
            "B"
        )

        average_score_a += score_a

        average_score_b += score_b

        rows.append({

            "Winner": winner,

            "Score A": score_a,

            "Score B": score_b,

            "Summary": result.get(
                "summary",
                ""
            )

        })

    df = pd.DataFrame(rows)

    report = {

        "cases": len(results),

        "A Wins": wins_a,

        "B Wins": wins_b,

        "Ties": ties,

        "Average Score A": round(
            average_score_a / len(results),
            2
        ),

        "Average Score B": round(
            average_score_b / len(results),
            2
        ),

        "Win Rate A": round(
            wins_a / len(results),
            2
        ),

        "Win Rate B": round(
            wins_b / len(results),
            2
        )

    }

    return df, report