const colors = {
  HIGH: "red",
  MEDIUM: "orange",
  LOW: "green"
};

export default function RiskBadge({ level }) {
  return (
    <span
      style={{
        background: colors[level] || "gray",
        color: "white",
        padding: "4px 8px",
        borderRadius: "4px",
        fontWeight: "bold"
      }}
    >
      {level}
    </span>
  );
}
