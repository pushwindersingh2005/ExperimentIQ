from analytics.conversion import conversion_rate
from analytics.lift import absolute_lift, relative_lift
from analytics.statistics import two_proportion_z_test
from analytics.confidence import confidence_interval
from analytics.business import estimate_business_impact
from decision.engine import make_recommendation
from decision.guardrails import check_refund_rate


control_users = 10000
control_conversions = 1840

treatment_users = 10000
treatment_conversions = 2050

control = conversion_rate(
    control_conversions,
    control_users
)

treatment = conversion_rate(
    treatment_conversions,
    treatment_users
)

absolute = absolute_lift(control, treatment)
relative = relative_lift(control, treatment)

result = two_proportion_z_test(
    control_conversions,
    control_users,
    treatment_conversions,
    treatment_users
)


print("Control conversion rate:", control)
print("Treatment conversion rate:", treatment)

print("Absolute lift:", absolute)
print("Relative lift:", relative)

print("Z-score:", result["z_score"])
print("P-value:", result["p_value"])
print("Statistically significant:", result["significant"])

ci = confidence_interval(
    control_conversions,
    control_users,
    treatment_conversions,
    treatment_users
)

print("95% Confidence Interval:")
print("Lower:", ci["lower"])
print("Upper:", ci["upper"])

business = estimate_business_impact(
    control_rate=control,
    treatment_rate=treatment,
    monthly_users=500000,
    average_order_value=1500,
    implementation_cost=2000000
)

print("Additional conversions:", business["additional_conversions"])
print("Additional revenue:", business["additional_revenue"])
print("ROI:", business["roi"])

refund_guardrail = check_refund_rate(
    control_rate=0.05,
    treatment_rate=0.055
)

print("Refund guardrail passed:", refund_guardrail["passed"])
print("Refund rate increase:", refund_guardrail["increase"])

recommendation = make_recommendation(
    significant=result["significant"],
    relative_lift=relative,
    roi=business["roi"],
    guardrails_passed=refund_guardrail["passed"]
)

print("Decision:", recommendation["decision"])
print("Reason:", recommendation["reason"])