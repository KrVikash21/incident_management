import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import Login from "./components/login";
import IncidentList from "./components/IncidentList";
import CreateIncident from "./components/CreateIncident";
import EditIncident from "./components/EditIncident";
import ViewIncident from "./components/ViewIncident";
import ForgotPassword from "./components/ForgotPassword";
import Register from "./components/register";



function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* DEFAULT */}
        <Route path="/" element={<Navigate to="/login" />} />

        {/* AUTH */}
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/forgot-password" element={<ForgotPassword />} />

        {/* INCIDENTS */}
        <Route path="/incidents" element={<IncidentList />} />
        <Route path="/create-incident" element={<CreateIncident />} />

        {/* VIEW → EDIT FLOW */}
        <Route path="/incidents/:id" element={<ViewIncident />} />
        <Route path="/edit-incident/:id" element={<EditIncident />} />
        <Route path="*" element={<p style={{ textAlign: "center", color: "#fff" }}>404 - Page Not Found</p>} />

      </Routes>
    </BrowserRouter>
  );
}

export default App;
