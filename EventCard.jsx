export default function EventCard({ bank, risk }) {
  const color =
    risk === "HIGH"
      ? "red"
      : risk === "MEDIUM"
      ? "orange"
      : "lime";

  return (
    <div
      style={{
        border: `2px solid ${color}`,
        borderRadius: "10px",
        padding: "16px",
        width: "180px",
        background: "#020617",
      }}
    >
      <h3 style={{ color: "white" }}>{bank}</h3>
      <p style={{ color, fontWeight: "bold" }}>{risk}</p>
    </div>
  );
}
