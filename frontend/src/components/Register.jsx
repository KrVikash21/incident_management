import { useState } from "react";
// react is library which helps us to build user interfaces
// use state is hook that allows us to manage state in functional components

import { Link } from "react-router-dom";

import PhoneInput from "react-phone-input-2";
import "react-phone-input-2/lib/style.css";
import api from "../services/api";
import axios from "axios";

export default function Register() {
  const [form, setForm] = useState({
    account_type: "", // Individual / Enterprise / Government
    first_name: "",
    last_name: "",
    email: "",
    password: "",
    confirm_password: "",
    phone_number: "",
    address: "",
    pincode: "",
    city: "",
    state: "",
    country: "",
  });

  const [error, setError] = useState("");

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handlePhoneChange = (value) => {
    setForm({ ...form, phone_number: value });
  };

  const handlePincodeBlur = async () => {
    if (!form.pincode) return;

    try {
      const res = await axios.get(`https://api.postalpincode.in/pincode/${form.pincode}`);
      const postData = res.data[0];
      if (postData.Status === "Success") {
        const place = postData.PostOffice[0];
        setForm({
          ...form,
          city: place.District,
          state: place.State,
          country: place.Country,
        });
      }
    } catch (err) {
      console.error(err);
    }
  };

  const handleRegister = async (e) => {
    e.preventDefault();
    setError("");

    if (!form.account_type) {
      setError("Please select account type");
      return;
    }

    if (form.password !== form.confirm_password) {
      setError("Passwords do not match");
      return;
    }

    try {
      await api.post("/auth/register", form);
      // alert("Registration successful");
    } catch (err) {
      console.error(err.response?.data);
      setError("Registration failed");
    }
  };

  return (
    <div style={styles.page}>
      <div style={styles.container}>
        <h2 style={styles.header}>Create Your Account</h2>
        <p style={styles.subHeader}>Register to manage your incidents securely</p>


        <form onSubmit={handleRegister} style={styles.form}>
          {/* Account Type Selection */}
          <div style={{ marginBottom: "15px" }}>
            <label style={{ fontWeight: "bold", color: "#fff" }}>
              Account Type <span style={{ color: "red" }}>*</span>
            </label>
            <div style={styles.accountTypeRow}>
              {["Individual", "Enterprise", "Government"].map((type, idx) => (
                <label key={idx} style={{
                  ...styles.accountTypeBtn,
                  backgroundColor: form.account_type === type ? "#4db8ff" : "#fff",
                  color: form.account_type === type ? "#000" : "#000",
                }}>
                  <input
                    type="radio"
                    name="account_type"
                    value={type}
                    checked={form.account_type === type}
                    onChange={() => setForm({ ...form, account_type: type })}
                  />
                  {type}
                </label>
              ))}
            </div>
          </div>

          {/* First Name and Last Name */}
          <div style={styles.row}>
            <div style={styles.halfField}>
              <label>
                First Name <span style={{ color: "red" }}>*</span>
              </label>
              <input
                name="first_name"
                value={form.first_name}
                onChange={handleChange}
                required
              />
            </div>
            <div style={styles.halfField}>
              <label>
                Last Name <span style={{ color: "red" }}>*</span>
              </label>
              <input
                name="last_name"
                value={form.last_name}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          {/* Email */}
          <div style={styles.field}>
            <label>
              Email <span style={{ color: "red" }}>*</span>
            </label>
            <input
              name="email"
              type="email"
              value={form.email}
              onChange={handleChange}
              required
            />
          </div>

          {/* Password / Confirm Password */}
          <div style={styles.row}>
            <div style={styles.halfField}>
              <label>
                Password <span style={{ color: "red" }}>*</span>
              </label>
              <input
                name="password"
                type="password"
                value={form.password}
                onChange={handleChange}
                required
              />
            </div>
            <div style={styles.halfField}>
              <label>
                Confirm Password <span style={{ color: "red" }}>*</span>
              </label>
              <input
                name="confirm_password"
                type="password"
                value={form.confirm_password}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          {/* Phone */}
          <div style={styles.field}>
            <label>
              Phone Number <span style={{ color: "red" }}>*</span>
            </label>
            <PhoneInput
              country={"in"}
              value={form.phone_number}
              onChange={handlePhoneChange}
              inputStyle={{ width: "100%", color: "#000" }}
            />
          </div>

          {/* Address */}
          <div style={styles.field}>
            <label>
              Address <span style={{ color: "red" }}>*</span>
            </label>
            <input
              name="address"
              value={form.address}
              onChange={handleChange}
              required
            />
          </div>

          {/* Pincode */}
          <div style={styles.field}>
            <label>
              Pincode <span style={{ color: "red" }}>*</span>
            </label>
            <input
              name="pincode"
              value={form.pincode}
              onChange={handleChange}
              onBlur={handlePincodeBlur}
              required
            />
          </div>

          {/* City/State/Country */}
          <div style={styles.field}>
            <label>City</label>
            <input name="city" value={form.city} readOnly />
          </div>
          <div style={styles.field}>
            <label>State</label>
            <input name="state" value={form.state} readOnly />
          </div>
          <div style={styles.field}>
            <label>Country</label>
            <input name="country" value={form.country} readOnly />
          </div>

          <button type="submit" style={styles.button}>
            REGISTER
          </button>
        </form>

        {error && <p style={styles.error}>{error}</p>}

        <p style={styles.footer}>
          Already have an account? <Link to="/login">Login</Link>
        </p>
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

  container: {
    width: "520px",
    maxWidth: "95%",
    padding: "42px",
    borderRadius: "16px",
    background: "#0b0b0b",
    boxShadow: "0 25px 60px rgba(0,0,0,0.45)",
  },

  header: {
    color: "#ffffff",
    fontSize: "30px",
    fontWeight: "700",
    textAlign: "center",
    marginBottom: "6px",
  },

  subHeader: {
    textAlign: "center",
    color: "#b5b5b5",
    fontSize: "14px",
    marginBottom: "28px",
  },

  form: {
    display: "flex",
    flexDirection: "column",
    gap: "18px",
  },

  row: {
    display: "flex",
    gap: "14px",
  },

  halfField: {
    flex: 1,
    display: "flex",
    flexDirection: "column",
  },

  field: {
    display: "flex",
    flexDirection: "column",
  },

  accountTypeRow: {
    display: "flex",
    gap: "12px",
    marginTop: "8px",
  },

  accountTypeBtn: {
    flex: 1,
    padding: "12px",
    borderRadius: "10px",
    fontSize: "14px",
    fontWeight: "600",
    border: "2px solid transparent",
    cursor: "pointer",
    transition: "all 0.25s ease",
    display: "flex",
    alignItems: "center",
  },

  inputBase: {
    marginTop: "6px",
    padding: "12px",
    borderRadius: "10px",
    border: "1px solid #ccc",
    fontSize: "14px",
  },

  button: {
    padding: "14px",
    background: "linear-gradient(135deg, #4db8ff, #2f80ed)",
    color: "#000",
    fontSize: "16px",
    fontWeight: "700",
    border: "none",
    borderRadius: "12px",
    cursor: "pointer",
    marginTop: "10px",
    transition: "transform 0.2s ease",
  },

  error: {
    marginTop: "12px",
    textAlign: "center",
    color: "#ff6b6b",
    fontWeight: "600",
  },

  footer: {
    marginTop: "22px",
    fontSize: "14px",
    textAlign: "center",
    color: "#cfcfcf",
  },
};
