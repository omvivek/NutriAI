import { useState } from "react";
import { loginUser } from "../api";

export default function Login({ setToken }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [result, setResult] = useState("");

  const handleLogin = async () => {
    try {
      const res = await loginUser(email, password);
      setResult(JSON.stringify(res, null, 2));
      setToken(res.access_token);
    } catch (err) {
      setResult(err.response?.data?.detail || err.message);
    }
  };

  return (
    <div>
      <h2>Login</h2>
      <input
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />
      <input
        placeholder="Password"
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />
      <button onClick={handleLogin}>Login</button>
      <pre>{result}</pre>
    </div>
  );
}
