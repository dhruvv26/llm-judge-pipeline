from judge.prompt_builder import PromptBuilder
from judge.llm_judge import judge
from judge.parser import parse_response


def consistency(test_case):
    """
    Test-Retest Validation

    Run the judge twice.

    If winner changes,
    judge is inconsistent.
    """

    prompt = PromptBuilder.build(test_case)

    response1 = judge(prompt)

    response2 = judge(prompt)

    result1 = parse_response(response1)

    result2 = parse_response(response2)

    winner1 = result1.get("winner", "Invalid")

    winner2 = result2.get("winner", "Invalid")

    return {

        "consistent": winner1 == winner2,

        "winner_run1": winner1,

        "winner_run2": winner2,

        "response1": result1,

        "response2": result2
    }