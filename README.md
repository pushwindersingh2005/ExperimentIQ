# ExperimentIQ

### A/B Testing & Product Decision Engine

ExperimentIQ is a lightweight full-stack experimentation platform that helps product teams evaluate A/B tests using **statistical significance, confidence intervals, business impact, ROI, and product guardrails**.

Instead of simply reporting whether an experiment "won", ExperimentIQ converts experiment results into an actionable **SHIP / DON'T SHIP** recommendation.

---

## 🚀 What It Does

ExperimentIQ takes experiment data such as:

- Control and treatment users
- Conversions
- Monthly users
- Average order value
- Implementation cost
- Refund rates

It then calculates:

- Conversion rates
- Absolute lift
- Relative lift
- Z-score
- P-value
- Statistical significance
- 95% confidence interval
- Estimated additional conversions
- Estimated revenue impact
- ROI
- Guardrail violations

Finally, the decision engine produces a product recommendation.

```text
Experiment Data
       ↓
Conversion Analysis
       ↓
Statistical Testing
       ↓
Confidence Interval
       ↓
Business Impact
       ↓
Guardrail Check
       ↓
SHIP / DON'T SHIP
