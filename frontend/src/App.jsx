import { useState } from "react";
import "./App.css";

function App() {
  const [form, setForm] = useState({
    control_users: 10000,
    control_conversions: 1840,
    treatment_users: 10000,
    treatment_conversions: 2050,
    monthly_users: 500000,
    average_order_value: 1500,
    implementation_cost: 2000000,
    control_refund_rate: 0.05,
    treatment_refund_rate: 0.055,
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: Number(e.target.value),
    });
  };

  const analyzeExperiment = async () => {
    setLoading(true);

    try {
      const response = await fetch("/api/analyze", {
      method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(form),
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error(error);
      alert("Could not connect to the backend.");
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <header>
        <h1>ExperimentIQ</h1>
        <p>A/B Testing Decision Engine</p>
      </header>

      <section className="card">
        <h2>Experiment Input</h2>

        <div className="grid">
          <Input
            label="Control Users"
            name="control_users"
            value={form.control_users}
            onChange={handleChange}
          />

          <Input
            label="Treatment Users"
            name="treatment_users"
            value={form.treatment_users}
            onChange={handleChange}
          />

          <Input
            label="Control Conversions"
            name="control_conversions"
            value={form.control_conversions}
            onChange={handleChange}
          />

          <Input
            label="Treatment Conversions"
            name="treatment_conversions"
            value={form.treatment_conversions}
            onChange={handleChange}
          />

          <Input
            label="Monthly Users"
            name="monthly_users"
            value={form.monthly_users}
            onChange={handleChange}
          />

          <Input
            label="Average Order Value"
            name="average_order_value"
            value={form.average_order_value}
            onChange={handleChange}
          />

          <Input
            label="Implementation Cost"
            name="implementation_cost"
            value={form.implementation_cost}
            onChange={handleChange}
          />

          <Input
            label="Control Refund Rate"
            name="control_refund_rate"
            value={form.control_refund_rate}
            onChange={handleChange}
            step="0.01"
          />

          <Input
            label="Treatment Refund Rate"
            name="treatment_refund_rate"
            value={form.treatment_refund_rate}
            onChange={handleChange}
            step="0.01"
          />
        </div>

        <button onClick={analyzeExperiment}>
          {loading ? "Analyzing..." : "Analyze Experiment"}
        </button>
      </section>

      {result && (
        <section className="card">
          <h2>Experiment Results</h2>

          <div className="metrics">
            <Metric
              title="Control Conversion"
              value={`${(result.control_conversion_rate * 100).toFixed(2)}%`}
            />

            <Metric
              title="Treatment Conversion"
              value={`${(result.treatment_conversion_rate * 100).toFixed(2)}%`}
            />

            <Metric
              title="Relative Lift"
              value={`${(result.relative_lift * 100).toFixed(2)}%`}
            />

            <Metric
              title="P-value"
              value={result.p_value.toFixed(6)}
            />
          </div>

          <div className="metrics">
            <Metric
              title="Revenue Impact"
              value={`₹${(
                result.business_impact.additional_revenue / 10000000
              ).toFixed(2)} Cr`}
            />

            <Metric
              title="ROI"
              value={`${(result.business_impact.roi * 100).toFixed(1)}%`}
            />

            <Metric
              title="95% CI Lower"
              value={`${(
                result.confidence_interval.lower * 100
              ).toFixed(2)}%`}
            />

            <Metric
              title="95% CI Upper"
              value={`${(
                result.confidence_interval.upper * 100
              ).toFixed(2)}%`}
            />
          </div>

          <div className="decision">
            <h3>{result.recommendation}</h3>
            <p>{result.reason}</p>
          </div>
        </section>
      )}
    </div>
  );
}

function Input({ label, name, value, onChange, step = "1" }) {
  return (
    <div className="input-group">
      <label>{label}</label>
      <input
        type="number"
        name={name}
        value={value}
        onChange={onChange}
        step={step}
      />
    </div>
  );
}

function Metric({ title, value }) {
  return (
    <div className="metric">
      <span>{title}</span>
      <strong>{value}</strong>
    </div>
  );
}

export default App;