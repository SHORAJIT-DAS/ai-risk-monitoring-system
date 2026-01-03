import { Doughnut } from "react-chartjs-2";
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(ArcElement, Tooltip, Legend);

export default function SeverityDonut({ high, medium, low }) {
  const data = {
    labels: ["High", "Medium", "Low"],
    datasets: [
      {
        data: [high, medium, low],
        backgroundColor: ["#ef4444", "#f59e0b", "#22c55e"],
        borderWidth: 2,
      },
    ],
  };

  return (
    <div style={{ width: "350px", height: "350px" }}>
      <Doughnut data={data} />
    </div>
  );
}
