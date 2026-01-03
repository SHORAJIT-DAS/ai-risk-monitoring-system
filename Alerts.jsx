import React from "react";

const alerts = [
  { id: 1, title: "High Risk Transaction Spike", severity: "HIGH", count: 12 },
  { id: 2, title: "Medium Risk Pattern Detected", severity: "MEDIUM", count: 7 },
  { id: 3, title: "Low Risk Login Anomaly", severity: "LOW", count: 3 },
];

const colorMap = {
  HIGH: "#ff4d4d",
  MEDIUM: "#ffb300",
  LOW: "#2ecc71",
};

export default function Alerts() {
  return (
    <div style={{ padding: 24, color: "white" }}>
      <h1>Alerts</h1>

      {alerts.map(alert => (
        <div
          key={alert.id}
          style={{
            borderLeft: `6px solid ${colorMap[alert.severity]}`,
            background: "#0b1220",
            padding: 16,
            marginBottom: 12,
            borderRadius: 8,
          }}
        >
          <h3>{alert.title}</h3>
          <p>Severity: <b style={{ color: colorMap[alert.severity] }}>{alert.severity}</b></p>
          <p>Triggered Events: {alert.count}</p>
        </div>
      ))}
    </div>
  );
}
