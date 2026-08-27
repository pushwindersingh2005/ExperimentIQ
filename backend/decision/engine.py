def make_recommendation(
    significant,
    relative_lift,
    roi,
    guardrails_passed=True
):
    if not significant:
        return {
            "decision": "RUN LONGER",
            "reason": "The experiment did not reach statistical significance."
        }

    if relative_lift < 0:
        return {
            "decision": "DON'T SHIP",
            "reason": "The treatment significantly reduced the primary metric."
        }

    if not guardrails_passed:
        return {
            "decision": "DON'T SHIP",
            "reason": "The treatment improved the primary metric but violated a guardrail metric."
        }

    if roi is not None and roi < 1:
        return {
            "decision": "ITERATE",
            "reason": "The treatment improved the metric, but the estimated return does not justify the implementation cost."
        }

    return {
        "decision": "SHIP",
        "reason": "The treatment produced a statistically significant improvement with positive business impact and passed all guardrails."
    }