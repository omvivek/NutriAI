import { useState } from "react";
import { getRecipes } from "../api";

export default function Recipes() {
  const [result, setResult] = useState("");

  const handleGetRecipes = async () => {
    const payload = {
      ingredients: ["tomato", "onion", "spinach"],
      max_calories: 500,
    };
    const res = await getRecipes(payload);
    setResult(JSON.stringify(res, null, 2));
  };

  return (
    <div>
      <h2>AI Recipes</h2>
      <button onClick={handleGetRecipes}>Get Recipes</button>
      <pre>{result}</pre>
    </div>
  );
}
