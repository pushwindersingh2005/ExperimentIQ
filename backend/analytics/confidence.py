from scipy.stats import norm


def confidence_interval(
    control_conversions,
    control_users,
    treatment_conversions,
    treatment_users,
    confidence=0.95
):
    control_rate = control_conversions / control_users
    treatment_rate = treatment_conversions / treatment_users

    difference = treatment_rate - control_rate

    standard_error = (
        control_rate * (1 - control_rate) / control_users
        + treatment_rate * (1 - treatment_rate) / treatment_users
    ) ** 0.5

    z_critical = norm.ppf(1 - (1 - confidence) / 2)

    margin_of_error = z_critical * standard_error

    lower = difference - margin_of_error
    upper = difference + margin_of_error

    return {
        "lower": lower,
        "upper": upper,
        "margin_of_error": margin_of_error
    }