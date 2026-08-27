def absolute_lift(control_rate, treatment_rate):
    return treatment_rate - control_rate


def relative_lift(control_rate, treatment_rate):
    if control_rate <= 0:
        raise ValueError("Control rate must be greater than 0")

    return (treatment_rate - control_rate) / control_rate