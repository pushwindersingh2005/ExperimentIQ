from scipy.stats import norm


def two_proportion_z_test(
    control_conversions,
    control_users,
    treatment_conversions,
    treatment_users
):
    control_rate = control_conversions / control_users
    treatment_rate = treatment_conversions / treatment_users

    pooled_rate = (
        control_conversions + treatment_conversions
    ) / (
        control_users + treatment_users
    )

    standard_error = (
        pooled_rate * (1 - pooled_rate)
        * (1 / control_users + 1 / treatment_users)
    ) ** 0.5

    z_score = (treatment_rate - control_rate) / standard_error

    p_value = 2 * (1 - norm.cdf(abs(z_score)))

    return {
        "z_score": float(z_score),
        "p_value": float(p_value),
        "significant": bool(p_value < 0.05)
    }