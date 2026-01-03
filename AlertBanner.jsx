export default function AlertBanner({ events }) {
  if (!Array.isArray(events) || events.length === 0) return null;

  const highCount = events.filter(e => e.severity === "HIGH").length;
  const mediumCount = events.filter(e => e.severity === "MEDIUM").length;

  if (highCount === 0 && mediumCount === 0) return null;

  const bannerStyle = {
    padding: "12px 16px",
    borderRadius: "6px",
    marginBottom: "20px",
    fontWeight: "bold",
    background:
      highCount > 0
        ? "linear-gradient(90deg, #7f1d1d, #dc2626)"
        : "linear-gradient(90deg, #78350f, #f59e0b)",
    color: "white",
  };

  return (
    <div style={bannerStyle}>
      {highCount > 0
        ? `🚨 CRITICAL ALERT: ${highCount} HIGH risk event(s) detected`
        : `⚠️ Warning: ${mediumCount} MEDIUM risk event(s) detected`}
    </div>
  );
}
