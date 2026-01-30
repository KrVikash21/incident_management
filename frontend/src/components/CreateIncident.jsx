import { useState } from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";

const styles = {
  page: {
    position: "fixed",
    inset: 0,
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    background: "linear-gradient(135deg, #0f2027, #203a43, #2c5364)",
    fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
  },

  logoutBtn: {
    position: "absolute",
    top: "25px",
    right: "35px",
    background: "#dc3545",
    color: "#fff",
    border: "none",
    padding: "10px 18px",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "15px",
    fontWeight: "600",
  },

  card: {
    background: "#ffffff",
    padding: "40px",
    borderRadius: "14px",
    width: "460px",
    boxShadow: "0 25px 50px rgba(0,0,0,0.25)",
    animation: "fadeIn 0.4s ease-in-out",
  },

  title: {
    textAlign: "center",
    marginBottom: "25px",
    fontSize: "28px",
    fontWeight: "700",
    color: "#1f2937",
  },

  form: {
    display: "flex",
    flexDirection: "column",
    gap: "18px",
  },

  input: {
    width: "100%",
    padding: "14px",
    marginTop: "8px",
    borderRadius: "8px",
    border: "1px solid #cbd5e1",
    fontSize: "16px",
    outline: "none",
  },

  textarea: {
    width: "100%",
    padding: "14px",
    marginTop: "8px",
    borderRadius: "8px",
    border: "1px solid #cbd5e1",
    resize: "none",
    fontSize: "16px",
    lineHeight: "1.5",
  },

  submitBtn: {
    marginTop: "15px",
    padding: "14px",
    background: "linear-gradient(135deg, #2563eb, #1e40af)",
    color: "#fff",
    border: "none",
    borderRadius: "10px",
    fontSize: "17px",
    fontWeight: "700",
    cursor: "pointer",
    transition: "transform 0.2s, box-shadow 0.2s",
  },
  backBtn: {
  position: "absolute",
  top: "25px",
  left: "35px",
  background: "rgba(255,255,255,0.15)",
  color: "#fff",
  border: "1px solid rgba(255,255,255,0.3)",
  padding: "10px 18px",
  borderRadius: "8px",
  cursor: "pointer",
  fontSize: "15px",
  fontWeight: "600",
  backdropFilter: "blur(6px)",
},

};

function CreateIncident() {
  const [form, setForm] = useState({
    incident_type: "Enterprise",
    incident_details: "",
    priority: "Low",
    status: "Open",
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post("/incidents/create", form);
      // alert("Incident created successfully");
      window.location.href = "/incidents";
    } catch (err) {
      console.error(err.response?.data);
      alert("Failed to create incident");
    }
  };
  const navigate = useNavigate();

  const logout = () => {
    localStorage.removeItem("token");
    window.location.href = "/login";
  };

  return (
    <div style={styles.page}>
      <button onClick={() => navigate("/incidents")} style={styles.backBtn}>
        ← Back
      </button>

      {/* LOGOUT */}
      <button onClick={logout} style={styles.logoutBtn}>
        Logout
      </button>

      {/* CARD */}
      <div style={styles.card}>
        <h2 style={styles.title}>Create Incident</h2>

        <form onSubmit={handleSubmit} style={styles.form}>
          <label>
            Incident Type
            <select
              name="incident_type"
              value={form.incident_type}
              onChange={handleChange}
              style={styles.input}
            >
              <option value="Enterprise">Enterprise</option>
              <option value="Government">Government</option>
            </select>
          </label>

          <label>
            Incident Details
            <textarea
              name="incident_details"
              placeholder="Describe the incident clearly..."
              value={form.incident_details}
              onChange={handleChange}
              required
              rows="4"
              style={styles.textarea}
            />
          </label>

          <label>
            Priority
            <select
              name="priority"
              value={form.priority}
              onChange={handleChange}
              style={styles.input}
            >
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>
          </label>

          <button type="submit" style={styles.submitBtn}>
            Create Incident
          </button>
        </form>
      </div>
    </div>
  );
}
export default CreateIncident;

