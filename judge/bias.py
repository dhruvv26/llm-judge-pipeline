from judge.prompt_builder import PromptBuilder
from judge.llm_judge import judge
from judge.parser import parse_response


def position_bias(test_case):
    """
    Detects position bias by judging:

    A vs B
    and

    B vs A

    If the winner changes because of position,
    we count it as a flip.
    """

    # Original order
    prompt1 = PromptBuilder.build(test_case)

    response1 = judge(prompt1)

    result1 = parse_response(response1)

    # Swapped order
    swapped = test_case.copy()

    swapped["output_a"] = test_case["output_b"]
    swapped["output_b"] = test_case["output_a"]

    prompt2 = PromptBuilder.build(swapped)

    response2 = judge(prompt2)

    result2 = parse_response(response2)

    winner1 = result1.get("winner", "Invalid")
    winner2 = result2.get("winner", "Invalid")

    flip = False

    if winner1 == "A" and winner2 == "A":
        flip = True

    elif winner1 == "B" and winner2 == "B":
        flip = True

    return {

        "winner_original": winner1,

        "winner_swapped": winner2,

        "flip": flip,

        "result_original": result1,

        "result_swapped": result2
    }