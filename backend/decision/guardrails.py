def check_refund_rate(control_rate, treatment_rate, max_increase=0.01):
    increase = treatment_rate - control_rate

    return {
        "passed": increase <= max_increase,
        "increase": increase
    }