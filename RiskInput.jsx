import { useState } from "react";

export default function RiskInput() {
  const [text, setText] = useState("");
  const [risk, setRisk] = useState(null);

  function calculateRisk() {
    let score = 0;
    if (text.includes("loss")) score += 40;
    if (text.includes("fraud")) score += 50;
    if (text.includes("delay")) score += 20;
    setRisk(score);
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>Bank Statement Risk</h1>
      <textarea
        rows="5"
        style={{ width: "400px" }}
        onChange={e => setText(e.target.value)}
      />
      <br />
      <button onClick={calculateRisk}>Analyze</button>
      {risk !== null && <h3>Risk Score: {risk}</h3>}
    </div>
  );
}
