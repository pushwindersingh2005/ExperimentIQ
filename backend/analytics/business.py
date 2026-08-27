def estimate_business_impact(
    control_rate,
    treatment_rate,
    monthly_users,
    average_order_value,
    implementation_cost=0
):
    additional_conversions = (
        monthly_users * (treatment_rate - control_rate)
    )

    additional_revenue = (
        additional_conversions * average_order_value
    )

    if implementation_cost > 0:
        roi = (
            (additional_revenue - implementation_cost)
            / implementation_cost
        )
    else:
        roi = None

    return {
        "additional_conversions": additional_conversions,
        "additional_revenue": additional_revenue,
        "roi": roi
    }