import { useEffect, useState } from "react";
import api from "../services/api";
import { Link } from "react-router-dom";

export default function IncidentList() {
  const [incidents, setIncidents] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    fetchIncidents();
  }, []);

  const fetchIncidents = async () => {
    try {
      const res = await api.get("/incidents");
      setIncidents(res.data.incidents);
    } catch (err) {
      console.error("Failed to load incidents", err);
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    window.location.href = "/login";
  };

  const filteredIncidents = incidents.filter((i) =>
    i.incident_id.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div style={styles.page}>
      {/* LOGOUT */}
      <button onClick={logout} style={styles.logoutBtn}>
        Logout
      </button>

      <div style={styles.container}>
        <div style={styles.header}>
          <h2>My Incidents</h2>

          <Link to="/create-incident">
            <button style={styles.primaryBtn}>+ Create Incident</button>
          </Link>
        </div>

        {/* SEARCH */}
        <input
          type="text"
          placeholder="Search by Incident ID..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={styles.search}
        />

        {/* TABLE */}
        <table style={styles.table}>
          <thead>
            <tr style={styles.table_row}>
              <th>Incident ID</th>
              <th>Priority</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            {filteredIncidents.length === 0 ? (
              <tr style={styles.table_row}>
                <td colSpan="4" style={styles.empty}>
                  No incidents found
                </td>
              </tr>
            ) : (
              filteredIncidents.map((i) => (
                <tr style={styles.table_row} key={i.incident_id}>
                  <td>{i.incident_id}</td>

                  <td>
                    <span style={styles.priority(i.priority)}>
                      {i.priority}
                    </span>
                  </td>

                  <td>
                    <span style={styles.status(i.status)}>
                      {i.status}
                    </span>
                  </td>

                 <td style={styles.actions}>
                    <Link
                      to={`/incidents/${i.incident_id}`}
                      style={styles.viewBtn}
                    >
                      View
                    </Link>

                    <Link
                      to={`/edit-incident/${i.incident_id}`}
                      style={styles.editBtn}
                    >
                      Edit
                    </Link>
                  </td>

                </tr>
              ))
            )}
          </tbody>
        </table>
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

  logoutBtn: {
    position: "absolute",
    top: "20px",
    right: "30px",
    background: "#dc3545",
    color: "#fff",
    border: "none",
    padding: "10px 18px",
    borderRadius: "8px",
    fontSize: "15px",
    cursor: "pointer",
  },

  container: {
    background: "#fff",
    padding: "30px",
    borderRadius: "14px",
    width: "850px",
    boxShadow: "0 15px 40px rgba(0,0,0,0.25)",
  },

  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "20px",
  },

  primaryBtn: {
    background: "#0d6efd",
    color: "#fff",
    border: "none",
    padding: "12px 20px",
    borderRadius: "10px",
    fontSize: "15px",
    fontWeight: "bold",
    cursor: "pointer",
  },

  search: {
    width: "320px",
    padding: "10px",
    marginBottom: "20px",
    borderRadius: "10px",
    border: "1px solid #ccc",
    fontSize: "14px",
  },

  table: {
    width: "100%",
    borderCollapse: "separate",
    borderSpacing: "0 10px",
    textAlign: "left",
  },

  table_row: {
    background: "#f8f9fa",
    borderRadius: "10px",
    height: "50px",
    fontSize: "14px",
    fontWeight: "500",
    color: "#333",
    
  },

  actions: {
    display: "flex",
    gap: "10px",
  },

  viewBtn: {
    padding: "6px 14px",
    borderRadius: "8px",
    background: "#6c757d",
    color: "#fff",
    textDecoration: "none",
    fontSize: "14px",
    fontWeight: "bold",
  },

  editBtn: {
    padding: "6px 14px",
    borderRadius: "8px",
    background: "#0d6efd",
    color: "#fff",
    textDecoration: "none",
    fontSize: "14px",
    fontWeight: "bold",
  },

  empty: {
    textAlign: "center",
    padding: "30px",
    fontSize: "16px",
    color: "#666",
  },

  priority: (value) => ({
    padding: "6px 14px",
    borderRadius: "20px",
    color: "#fff",
    fontSize: "13px",
    fontWeight: "bold",
    background:
      value === "High"
        ? "#dc3545"
        : value === "Medium"
        ? "#ffc107"
        : "#198754",
  }),

  status: (value) => ({
    padding: "6px 14px",
    borderRadius: "20px",
    color: "#fff",
    fontSize: "13px",
    fontWeight: "bold",
    background:
      value === "Open"
        ? "#0d6efd"
        : value === "In Progress"
        ? "#6f42c1"
        : "#198754",
  }),
};
