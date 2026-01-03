export default function StatCard({ title, value, color }) {
  return (
    <div
      style={{
        padding: "16px",
        background: "#1f2933",
        borderRadius: "8px",
        color,
      }}
    >
      <h4>{title}</h4>
      <h2>{value}</h2>
    </div>
  );
}
