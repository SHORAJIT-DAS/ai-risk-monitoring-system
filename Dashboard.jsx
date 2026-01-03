import { useEffect, useState } from "react";
import { fetchEvents } from "../api/api";
import EventCard from "../components/EventCard";
import SeverityDonut from "../components/charts/SeverityDonut";
import RiskTrend from "../components/charts/RiskTrend";

export default function Dashboard() {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    fetchEvents().then(setEvents);
  }, []);

  const high = events.filter(e => e.risk === "HIGH").length;
  const medium = events.filter(e => e.risk === "MEDIUM").length;
  const low = events.filter(e => e.risk === "LOW").length;

  return (
    <div style={{ padding: "30px", color: "white" }}>
      <h1>AI Risk Dashboard</h1>

      {/* BIG VISUALS */}
      <div style={{ display: "flex", gap: "60px", marginBottom: "40px" }}>
        <SeverityDonut high={high} medium={medium} low={low} />
        <RiskTrend />
      </div>

      {/* EVENTS */}
      <h2>Risk Events</h2>
      <div style={{ display: "flex", gap: "20px" }}>
        {events.map((e, i) => (
          <EventCard key={i} bank={e.bank} risk={e.risk} />
        ))}
      </div>
    </div>
  );
}
