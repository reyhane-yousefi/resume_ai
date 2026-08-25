import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import "./Dashboard.css";
import { getCurrentUser } from "../api";

function Dashboard() {
    const { t, i18n } = useTranslation();
    const navigate = useNavigate();

    const isPersian = i18n.language === "fa";

    const [user, setUser] = useState(null);
    const [userLoading, setUserLoading] = useState(true);

    useEffect(() => {
        document.documentElement.lang = isPersian
            ? "fa"
            : "en";

        document.documentElement.dir = isPersian
            ? "rtl"
            : "ltr";

        const token = localStorage.getItem(
            "access_token"
        );

        if (!token) {
            setUserLoading(false);
            navigate("/login");
            return;
        }

        const loadUser = async () => {
            try {
                const data = await getCurrentUser();
                setUser(data);
            } catch (error) {
                localStorage.removeItem(
                    "access_token"
                );

                localStorage.removeItem(
                    "refresh_token"
                );

                navigate("/login");
            } finally {
                setUserLoading(false);
            }
        };

        loadUser();
    }, [isPersian, navigate]);

    const changeLanguage = (language) => {
        i18n.changeLanguage(language);

        localStorage.setItem(
            "language",
            language
        );
    };

    const handleLogout = () => {
        const confirmed = window.confirm(
            isPersian
                ? "آیا مطمئن هستید که می‌خواهید خارج شوید؟"
                : "Are you sure you want to log out?"
        );

        if (!confirmed) {
            return;
        }

        localStorage.removeItem(
            "access_token"
        );

        localStorage.removeItem(
            "refresh_token"
        );

        navigate("/login");
    };

    return (
        <div className="dashboard-page">

            <header className="dashboard-header">

                <Link
                    to="/"
                    className="dashboard-logo"
                >
                    {t("appName")}
                </Link>

                <div className="dashboard-header-actions">

                    <div className="language-switcher">

                        <button
                            type="button"
                            onClick={() =>
                                changeLanguage("en")
                            }
                            className={
                                !isPersian
                                    ? "language-button active"
                                    : "language-button"
                            }
                        >
                            EN
                        </button>

                        <button
                            type="button"
                            onClick={() =>
                                changeLanguage("fa")
                            }
                            className={
                                isPersian
                                    ? "language-button active"
                                    : "language-button"
                            }
                        >
                            فارسی
                        </button>

                    </div>

                    <button
                        type="button"
                        className="dashboard-logout"
                        onClick={handleLogout}
                    >
                        {isPersian
                            ? "خروج"
                            : "Logout"}
                    </button>

                </div>

            </header>

            <main className="dashboard-main">

                <section className="dashboard-welcome">

                    <h1>
                        <span className="welcome-text">
                            {isPersian
                                ? "خوش آمدید"
                                : "Welcome back"}
                        </span>{" "}
                        <span className="welcome-emoji">
                            👋
                        </span>
                    </h1>

                    <p>
                        {isPersian
                            ? "رزومه خود را مدیریت کنید، تحلیل کنید و با فرصت‌های شغلی مقایسه کنید."
                            : "Manage your resume, analyze it, and match it with job opportunities."}
                    </p>

                </section>

                <section className="dashboard-grid">

                    {/* My Resume */}

                    <div className="dashboard-card dashboard-card-primary">

                        <div className="dashboard-card-icon">
                            📄
                        </div>

                        <h2>
                            {isPersian
                                ? "رزومه من"
                                : "My Resume"}
                        </h2>

                        <p>
                            {isPersian
                                ? "رزومه خود را آپلود و مدیریت کنید."
                                : "Upload and manage your resume."}
                        </p>

                        <Link
                            to="/resume"
                            className="dashboard-card-button"
                        >
                            {isPersian
                                ? "آپلود رزومه"
                                : "Upload Resume"}
                        </Link>

                    </div>


                    {/* Resume Analysis */}

                    <div className="dashboard-card">

                        <div className="dashboard-card-icon">
                            📊
                        </div>

                        <h2>
                            {isPersian
                                ? "تحلیل رزومه"
                                : "Resume Analysis"}
                        </h2>

                        <p>
                            {isPersian
                                ? "مهارت‌ها، ساختار و وضعیت رزومه خود را بررسی کنید."
                                : "Review your resume skills, structure, and analysis."}
                        </p>

                        <Link
                            to="/resume-analysis"
                            className="dashboard-card-button"
                        >
                            {isPersian
                                ? "تحلیل رزومه"
                                : "Analyze Resume"}
                        </Link>

                    </div>


                    {/* Job Match */}

                    <div className="dashboard-card">

                        <div className="dashboard-card-icon">
                            🎯
                        </div>

                        <h2>
                            {isPersian
                                ? "تطبیق شغلی"
                                : "Job Match"}
                        </h2>

                        <p>
                            {isPersian
                                ? "رزومه خود را با فرصت‌های شغلی مقایسه کنید و میزان تطابق را ببینید."
                                : "Compare your resume with job opportunities and see your match score."}
                        </p>

                        <Link
                            to="/job-match"
                            className="dashboard-card-button"
                        >
                            {isPersian
                                ? "شروع تطبیق"
                                : "Start Matching"}
                        </Link>

                    </div>

                </section>

            </main>

            <footer className="dashboard-footer">
                {t("footer")}
            </footer>

        </div>
    );
}

export default Dashboard;