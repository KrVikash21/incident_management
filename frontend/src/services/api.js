import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000/api",
  headers: {
    "Content-Type": "application/json",
  },
});

// 🔐 Request interceptor → Attach JWT
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token");

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

// 🚫 Response interceptor → Handle expired token
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response && error.response.status === 401) {
      // optional: auto logout
      localStorage.removeItem("access_token");
      localStorage.removeItem("refresh_token");
      // localStorage.clear()

      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

export default api;
