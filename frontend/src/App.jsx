import { useState } from "react";
import Register from "./components/Register";
import Login from "./components/Login";
import DietPlan from "./components/DietPlan";
import Recipes from "./components/Recipes";

function App() {
  const [token, setToken] = useState("");

  return (
    <div style={{ padding: "20px" }}>
      <h1>NutriAI Frontend Test</h1>
      <Register />
      <Login setToken={setToken} />
      { (
        <>
          <DietPlan />
          <Recipes />
        </>
      )}
    </div>
  );
}

export default App;
