import { useState } from "react";
import { getDietPlan } from "../api";

export default function DietPlan() {
  const [result, setResult] = useState("");

  const handleGetDiet = async () => {
    const payload = {
      age: 25,
      weight: 70,
      height: 175,
      goal: "lose weight",
      diet_type: "vegetarian",
    };
    const res = await getDietPlan(payload);
    setResult(JSON.stringify(res, null, 2));
  };

  return (
    <div>
      <h2>AI Diet Plan</h2>
      <button onClick={handleGetDiet}>Get Diet Plan</button>
      <pre>{result}</pre>
    </div>
  );
}
