import React from "react";

const timeline = [
  { phase: "Initiate Risk Assessment", date: "Oct 22", owner: "Risk Consultant" },
  { phase: "Establish Risk Team", date: "Nov 05", owner: "Executives" },
  { phase: "Detailed Risk Analysis", date: "Dec 10", owner: "Risk Manager" },
  { phase: "Mitigation Planning", date: "Jan 08", owner: "Risk Team" },
  { phase: "Final Review", date: "Feb 21", owner: "Executives" },
];

export default function Timeline() {
  return (
    <div style={{ padding: 24, color: "white" }}>
      <h1>Strategic Risk Management Timeline</h1>

      <div style={{ marginTop: 24 }}>
        {timeline.map((item, index) => (
          <div
            key={index}
            style={{
              display: "flex",
              alignItems: "center",
              marginBottom: 16,
            }}
          >
            <div
              style={{
                width: 12,
                height: 12,
                borderRadius: "50%",
                background: "#4da3ff",
                marginRight: 16,
              }}
            />
            <div>
              <h3 style={{ margin: 0 }}>{item.phase}</h3>
              <small>{item.date} • {item.owner}</small>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
