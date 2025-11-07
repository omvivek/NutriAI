import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

let token = "";

export const setToken = (newToken) => {
  token = newToken;
};

export const registerUser = async (email, password) => {
  const res = await axios.post(`${API_URL}/users/register`, {
    email,
    password,
  });
  return res.data;
};

export const loginUser = async (email, password) => {
  const res = await axios.post(`${API_URL}/users/login`, { email, password });
  if (res.data.access_token) setToken(res.data.access_token);
  return res.data;
};

export const getDietPlan = async (payload) => {
  const res = await axios.post(`${API_URL}/ai/diet-plan`, payload, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return res.data;
};

export const getRecipes = async (payload) => {
  const res = await axios.post(`${API_URL}/ai/recipes`, payload, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return res.data;
};
