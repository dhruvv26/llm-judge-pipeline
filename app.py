import os
import json
import time

from dotenv import load_dotenv

from judge.prompt_builder import PromptBuilder
from judge.llm_judge import judge
from judge.parser import parse_response
from judge.metrics import create_report
from judge.chart import generate_chart
from utils.logger import log

load_dotenv()

TEST_FILE = "test_suite/test_cases.json"


def load_suite():
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(report):
    os.makedirs("reports", exist_ok=True)

    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)


def main():

    # Evaluate only first 5 cases to stay within free-tier quota
    suite = load_suite()[:5]

    results = []

    total_latency = 0
    total_tokens = 0
    api_calls = 0

    print("=" * 60)
    print("Running LLM Judge Pipeline...")
    print("=" * 60)

    for case in suite:

        print(f"\nEvaluating Case {case['id']}")

        prompt = PromptBuilder.build(case)

        start = time.time()

        raw = judge(prompt)

        api_calls += 1

        latency = time.time() - start

        total_latency += latency

        log(prompt, raw)

        verdict = parse_response(raw)

        verdict["latency"] = round(latency, 3)

        verdict["position_bias"] = "Skipped (Free Tier)"

        verdict["consistency"] = "Skipped (Free Tier)"

        total_tokens += len(prompt.split()) + len(raw.split())

        results.append(verdict)

    df, summary = create_report(results)

    summary["Average Latency (s)"] = round(
        total_latency / len(results), 3
    )

    summary["Approx Tokens"] = total_tokens

    summary["API Calls"] = api_calls

    summary["Estimated Cost"] = "$0.00 (Gemini Free Tier)"

    summary["Validation"] = "Skipped (Free Tier API Limit)"

    summary["Pass Rate"] = round(
        (summary["A Wins"] + summary["Ties"]) /
        summary["cases"],
        2
    )

    if summary["A Wins"] > summary["B Wins"]:
        summary["Overall Winner"] = "Configuration A"

    elif summary["B Wins"] > summary["A Wins"]:
        summary["Overall Winner"] = "Configuration B"

    else:
        summary["Overall Winner"] = "Tie"

    save_json(summary)

    os.makedirs("reports", exist_ok=True)

    df.to_csv(
        "reports/report.csv",
        index=False
    )

    generate_chart(
        "reports/report.csv"
    )

    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nReports generated successfully!")

    print("reports/report.json")
    print("reports/report.csv")
    print("reports/charts.png")


if __name__ == "__main__":
    main()