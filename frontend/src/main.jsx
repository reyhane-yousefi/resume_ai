import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import {
    BrowserRouter,
    Routes,
    Route,
} from "react-router-dom";

import "./index.css";
import "./i18n";
import "./App.css";

import App from "./App.jsx";
import Login from "./pages/login.jsx";
import Register from "./pages/register.jsx";
import Dashboard from "./pages/dashboard.jsx";
import Resume from "./pages/resume.jsx";
import ResumeAnalysis from "./pages/resumeanalysis.jsx";
import AIRecommendations from "./pages/airecommendations.jsx";
import JobMatch from "./pages/jobmatch.jsx";


createRoot(document.getElementById("root")).render(
    <StrictMode>
        <BrowserRouter>
            <Routes>

                <Route
                    path="/"
                    element={<App />}
                />

                <Route
                    path="/login"
                    element={<Login />}
                />

                <Route
                    path="/register"
                    element={<Register />}
                />
                <Route
                    path="/dashboard"
                    element={<Dashboard />}
                />
                <Route
                    path="/resume"
                    element={<Resume />}
                />
               
                <Route
                    path="/resume-analysis"
                    element={<ResumeAnalysis />}
                />

                <Route
                    path="/ai-recommendations"
                    element={<AIRecommendations />}
                />

                <Route
                    path="/job-match"
                    element={<JobMatch />}
                />

            </Routes>
        </BrowserRouter>
    </StrictMode>
);