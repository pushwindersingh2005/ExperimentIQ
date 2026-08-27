from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.analytics.conversion import conversion_rate
from backend.analytics.lift import absolute_lift, relative_lift
from backend.analytics.statistics import two_proportion_z_test
from backend.analytics.confidence import confidence_interval
from backend.analytics.business import estimate_business_impact
from backend.decision.guardrails import check_refund_rate
from backend.decision.engine import make_recommendation


app = FastAPI(title="ExperimentIQ API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Experiment(BaseModel):
    control_users: int
    control_conversions: int

    treatment_users: int
    treatment_conversions: int

    monthly_users: int
    average_order_value: float
    implementation_cost: float

    control_refund_rate: float
    treatment_refund_rate: float


@app.get("/")
def home():
    return {"message": "ExperimentIQ API is running"}


@app.post("/analyze")
def analyze_experiment(data: Experiment):

    control_rate = conversion_rate(
        data.control_conversions,
        data.control_users
    )

    treatment_rate = conversion_rate(
        data.treatment_conversions,
        data.treatment_users
    )

    absolute = absolute_lift(
        control_rate,
        treatment_rate
    )

    relative = relative_lift(
        control_rate,
        treatment_rate
    )

    statistical_result = two_proportion_z_test(
        data.control_conversions,
        data.control_users,
        data.treatment_conversions,
        data.treatment_users
    )

    confidence = confidence_interval(
        data.control_conversions,
        data.control_users,
        data.treatment_conversions,
        data.treatment_users
    )

    business = estimate_business_impact(
        control_rate,
        treatment_rate,
        data.monthly_users,
        data.average_order_value,
        data.implementation_cost
    )

    refund_guardrail = check_refund_rate(
        data.control_refund_rate,
        data.treatment_refund_rate
    )

    recommendation = make_recommendation(
        significant=statistical_result["significant"],
        relative_lift=relative,
        roi=business["roi"],
        guardrails_passed=refund_guardrail["passed"]
    )

    return {
        "control_conversion_rate": control_rate,
        "treatment_conversion_rate": treatment_rate,
        "absolute_lift": absolute,
        "relative_lift": relative,

        "z_score": statistical_result["z_score"],
        "p_value": statistical_result["p_value"],
        "statistically_significant": statistical_result["significant"],

        "confidence_interval": {
            "lower": confidence["lower"],
            "upper": confidence["upper"]
        },

        "business_impact": {
            "additional_conversions": business["additional_conversions"],
            "additional_revenue": business["additional_revenue"],
            "roi": business["roi"]
        },

        "guardrails": {
            "refund_rate_passed": refund_guardrail["passed"],
            "refund_rate_increase": refund_guardrail["increase"]
        },

        "recommendation": recommendation["decision"],
        "reason": recommendation["reason"]
    }