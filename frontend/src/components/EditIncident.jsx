import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../services/api";

export default function EditIncident() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [incident, setIncident] = useState(null);
  const [isFetchedClosed, setIsFetchedClosed] = useState(false);

  useEffect(() => {
    api.get(`/incidents/${id}`)
      .then((res) => {
        setIncident(res.data);
        if (res.data.status === "Closed") {
          setIsFetchedClosed(true);
        }
      })
      .catch((err) => console.error(err));
  }, [id]);

  const handleChange = (e) => {
    setIncident({ ...incident, [e.target.name]: e.target.value });
  };

  const updateIncident = async () => {
    try {
      await api.put(`/incidents/${id}/update`, incident);
      // alert("Incident updated");
      navigate("/incidents");
    } catch (err) {
      console.error(err.response?.data);
      alert("Update failed");
    }
    finally{
      console.log('succes')
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  if (!incident) return <p style={{ textAlign: "center", color: "#fff" }}>Loading...</p>;

  const isReadOnly = isFetchedClosed && incident.status === "Closed";

  return (
    <div style={styles.page}>
      {/* BACK */}
      <button onClick={() => navigate("/incidents")} style={styles.backBtn}>
        ← Back
      </button>

      {/* LOGOUT */}
      <button onClick={logout} style={styles.logoutBtn}>
        Logout
      </button>

      {/* CARD */}
      <div style={styles.card}>
        <h2 style={styles.title}>
          Edit Incident
          <div style={styles.subTitle}>
            Incident ID: {incident.incident_id}
          </div>
        </h2>

        <label style={styles.label}>
          Incident Details
          <textarea
            name="incident_details"
            value={incident.incident_details}
            onChange={handleChange}
            disabled={isReadOnly}
            rows="4"
            style={isReadOnly ? styles.disabledField : styles.textarea}
          />
        </label>

        <label style={styles.label}>
          Priority
          <select
            name="priority"
            value={incident.priority}
            onChange={handleChange}
            disabled={isReadOnly}
            style={isReadOnly ? styles.disabledField : styles.input}
          >
            <option value="High">High</option>
            <option value="Medium">Medium</option>
            <option value="Low">Low</option>
          </select>
        </label>

        <label style={styles.label}>
          Status
          <select
            name="status"
            value={incident.status}
            onChange={handleChange}
            disabled={isReadOnly}
            style={isReadOnly ? styles.disabledField : styles.input}
          >
            <option value="Open">Open</option>
            <option value="In Progress">In Progress</option>
            <option value="Closed">Closed</option>
          </select>
        </label>

        {!isReadOnly && (
          <button onClick={updateIncident} style={styles.submitBtn}>
            Save Changes
          </button>
        )}

        {isReadOnly && (
          <p style={styles.lockedMsg}>
            🔒 This incident is closed and cannot be edited
          </p>
        )}
      </div>
    </div>
  );
}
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

  backBtn: {
    position: "absolute",
    top: "25px",
    left: "35px",
    background: "rgba(255,255,255,0.15)",
    color: "#fff",
    border: "1px solid rgba(255,255,255,0.3)",
    padding: "10px 18px",
    borderRadius: "10px",
    cursor: "pointer",
    fontSize: "16px",
    fontWeight: "600",
    backdropFilter: "blur(6px)",
  },

  logoutBtn: {
    position: "absolute",
    top: "25px",
    right: "35px",
    background: "#dc3545",
    color: "#fff",
    border: "none",
    padding: "10px 18px",
    borderRadius: "10px",
    cursor: "pointer",
    fontSize: "16px",
    fontWeight: "600",
  },

  card: {
    background: "#ffffff",
    padding: "40px",
    borderRadius: "16px",
    width: "480px",
    boxShadow: "0 30px 60px rgba(0,0,0,0.35)",
  },

  title: {
    textAlign: "center",
    marginBottom: "25px",
    fontSize: "30px",
    fontWeight: "700",
    color: "#1f2937",
  },

  subTitle: {
    fontSize: "15px",
    fontWeight: "500",
    color: "#6b7280",
    marginTop: "5px",
  },

  label: {
    fontSize: "17px",
    fontWeight: "600",
    color: "#374151",
    display: "block",
    marginBottom: "18px",
  },

  input: {
    width: "100%",
    padding: "14px",
    marginTop: "8px",
    borderRadius: "10px",
    border: "1px solid #cbd5e1",
    fontSize: "16px",
  },

  textarea: {
    width: "100%",
    padding: "14px",
    marginTop: "8px",
    borderRadius: "10px",
    border: "1px solid #cbd5e1",
    resize: "none",
    fontSize: "16px",
    lineHeight: "1.6",
  },

  disabledField: {
    width: "100%",
    padding: "14px",
    marginTop: "8px",
    borderRadius: "10px",
    border: "1px solid #e5e7eb",
    background: "#f3f4f6",
    fontSize: "16px",
    cursor: "not-allowed",
  },

  submitBtn: {
    marginTop: "20px",
    width: "100%",
    padding: "14px",
    background: "linear-gradient(135deg, #2563eb, #1e40af)",
    color: "#fff",
    border: "none",
    borderRadius: "12px",
    fontSize: "18px",
    fontWeight: "700",
    cursor: "pointer",
  },

  lockedMsg: {
    marginTop: "20px",
    textAlign: "center",
    color: "#dc3545",
    fontWeight: "700",
    fontSize: "16px",
  },
};
