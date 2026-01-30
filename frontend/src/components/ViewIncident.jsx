import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../services/api";


export default function ViewIncident() {
  const { id } = useParams();
  const navigate = useNavigate();
  

  const [incident, setIncident] = useState(null);
  // VARIABLE,METHOD TO UPDATEVARIABLE

  // ✅ MISSING STATES (FIX)
  const [printing, setPrinting] = useState(false);
  const [progress, setProgress] = useState(0);
  const [progressMsg, setProgressMsg] = useState("");

  useEffect(() => {
    api
      .get(`/incidents/${id}`)
      .then((res) => setIncident(res.data))
      .catch((err) => console.error(err));
      // ID AS DEPENDENCY TO REFETCH IF ID CHANGES
  }, [id]);

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };
  const [downloadUrl, setDownloadUrl] = useState(null); 
  const handlePrint = async () => {
    try {
      setPrinting(true);
      setProgress(0);
      setProgressMsg("Starting print...");
      setDownloadUrl(null);


      const res = await api.post(`/incidents/${id}/print/`);
      const { task_id } = res.data;

      const ws = new WebSocket(
        `ws://localhost:8000/ws/print-progress/${task_id}/`
      );
      
      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        setProgress(data.progress);
        setProgressMsg(data.message);
        if (data.file_url) {
          setDownloadUrl(data.file_url);
        }
        if (data.progress >= 100) {
          ws.close();
          setTimeout(() => setPrinting(false), 1500);
        }
      };

      ws.onerror = () => {
        setProgressMsg("WebSocket error");
        ws.close();
        setPrinting(false);
      };
    } catch (err) {
      console.error(err);
      setPrinting(false);
    }
  };

  if (!incident) {
    return <p style={{ color: "#fff", textAlign: "center" }}>Loading...</p>;
  }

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
          Incident Details
          <div style={styles.subTitle}>
            Incident ID: {incident.incident_id}
          </div>
        </h2>

        {/* BASIC INFO */}
        <div style={styles.grid}>
          <div style={styles.field}>
            <span style={styles.label}>Incident Type</span>
            <div style={styles.value}>{incident.incident_type}</div>
          </div>

          <div style={styles.field}>
            <span style={styles.label}>Reporter Name</span>
            <div style={styles.value}>{incident.reporter_name}</div>
          </div>
        </div>

        {/* DETAILS */}
        <div style={styles.field}>
          <span style={styles.label}>Incident Details</span>
          <div style={styles.valueBox}>{incident.incident_details}</div>
        </div>

        {/* STATUS */}
        <div style={styles.grid}>
          <div style={styles.field}>
            <span style={styles.label}>Priority</span>
            <div style={styles.value}>{incident.priority}</div>
          </div>

          <div style={styles.field}>
            <span style={styles.label}>Status</span>
            <div style={styles.value}>{incident.status}</div>
          </div>
        </div>

        {/* DATE */}
        <div style={styles.field}>
          <span style={styles.label}>Reported At</span>
          <div style={styles.value}>
            {new Date(incident.reported_at).toLocaleString()}
          </div>
        </div>

        {/* ACTION BUTTONS */}
        <button
          onClick={() => navigate(`/edit-incident/${id}`)}
          style={styles.editBtn}
        >
          ✏️ Edit Incident
        </button>

        <button
          onClick={handlePrint}
          style={styles.printBtn}
          disabled={printing}
        >
          🖨️ {printing ? "Printing..." : "Print Report"}
        </button>

        {/* PROGRESS */}
        {(printing || downloadUrl) && (
          <div style={styles.progressBox}>
            {printing && (
            <>
              <div style={styles.progressText}>{progressMsg}</div>

              <div style={styles.progressBar}>
                <div
                  style={{
                    ...styles.progressFill,
                    width: `${progress}%`,
                  }}
                />
              </div>

              <div style={styles.progressPercent}>{progress}%</div>
            </>
          )}

          {downloadUrl && (
            <a href={downloadUrl} target="_blank" rel="noopener noreferrer">
              <button style={styles.downloadBtn}>
                ⬇ Download Report
              </button>
            </a>
          )}
        </div>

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
    width: "520px",
    boxShadow: "0 30px 60px rgba(0,0,0,0.35)",
  },

  title: {
    textAlign: "center",
    marginBottom: "30px",
    fontSize: "30px",
    fontWeight: "700",
    color: "#1f2937",
  },

  subTitle: {
    fontSize: "15px",
    color: "#6b7280",
    marginTop: "5px",
  },

  field: {
    marginBottom: "20px",
  },

  label: {
    display: "block",
    fontSize: "16px",
    fontWeight: "600",
    color: "#374151",
    marginBottom: "6px",
  },

  value: {
    fontSize: "16px",
    color: "#111827",
    background: "#f9fafb",
    padding: "12px",
    borderRadius: "10px",
    border: "1px solid #e5e7eb",
  },

  valueBox: {
    fontSize: "16px",
    color: "#111827",
    background: "#f9fafb",
    padding: "14px",
    borderRadius: "10px",
    border: "1px solid #e5e7eb",
    lineHeight: "1.6",
  },

  grid: {
    display: "grid",
    gridTemplateColumns: "1fr 1fr",
    gap: "16px",
  },

  editBtn: {
    marginTop: "25px",
    width: "100%",
    padding: "14px",
    background: "linear-gradient(135deg, #10b981, #059669)",
    color: "#fff",
    border: "none",
    borderRadius: "12px",
    fontSize: "18px",
    fontWeight: "700",
    cursor: "pointer",
  },
  printBtn: {
  marginTop: "15px",
  width: "100%",
  padding: "14px",
  background: "linear-gradient(135deg, #6366f1, #4f46e5)",
  color: "#fff",
  border: "none",
  borderRadius: "12px",
  fontSize: "18px",
  fontWeight: "700",
  cursor: "pointer",
},

progressBox: {
  marginTop: "30px",
  textAlign: "center",
},

progressText: {
  fontSize: "16px",
  fontWeight: "600",
  marginBottom: "10px",
  color: "#374151",
},

progressBar: {
  height: "12px",
  width: "100%",
  background: "#e5e7eb",
  borderRadius: "999px",
  overflow: "hidden",
},

progressFill: {
  height: "100%",
  background: "linear-gradient(90deg, #10b981, #059669)",
  transition: "width 0.3s ease",
},

progressPercent: {
  marginTop: "8px",
  fontSize: "14px",
  fontWeight: "600",
  color: "#6b7280",
},
};
