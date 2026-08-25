import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";

function App() {
    const { t, i18n } = useTranslation();

    const isPersian = i18n.language === "fa";

    const [isLoggedIn, setIsLoggedIn] = useState(
        Boolean(localStorage.getItem("access_token"))
    );

    useEffect(() => {
        document.documentElement.lang = isPersian
            ? "fa"
            : "en";

        document.documentElement.dir = isPersian
            ? "rtl"
            : "ltr";

        setIsLoggedIn(
            Boolean(localStorage.getItem("access_token"))
        );
    }, [isPersian]);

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

        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");

        setIsLoggedIn(false);
    };

    return (
        <div className="app-container">

            <header className="app-header">

                <div className="app-logo">
                    {t("appName")}
                </div>

                <div className="header-actions">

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

                    {!isLoggedIn && (
                        <>
                            <Link
                                to="/login"
                                className="header-login"
                            >
                                {t("home.login")}
                            </Link>

                            <Link
                                to="/register"
                                className="header-register"
                            >
                                {t("home.register")}
                            </Link>
                        </>
                    )}

                    {isLoggedIn && (
                        <button
                            type="button"
                            onClick={handleLogout}
                            className="header-login"
                        >
                            {isPersian
                                ? "خروج"
                                : "Logout"}
                        </button>
                    )}

                </div>

            </header>

            <main className="app-main">

                <div className="hero-content">

                    <div className="hero-badge">
                        {t("home.badge")}
                    </div>
                    <h1 className="hero-title">
                        {t("home.titleLine1")}
                        <br />
                        {t("home.titleLine2")}
                    </h1>

                    <p className="hero-description">
                        {t("home.description")}
                    </p>

                    {!isLoggedIn && (
                        <div className="hero-actions">

                            <Link
                                to="/register"
                                className="hero-primary-button"
                            >
                                {t("home.getStarted")}
                            </Link>

                            <Link
                                to="/login"
                                className="hero-secondary-button"
                            >
                                {t("home.signIn")}
                            </Link>

                        </div>
                    )}

                    {isLoggedIn && (
                        <div className="hero-actions">

                            <Link
                                to="/dashboard"
                                className="hero-primary-button"
                            >
                                {isPersian
                                    ? " فضای کاری من"
                                    : "My Workspace"}
                            </Link>

                        </div>
                    )}

                    <div className="features-grid">

                        <Feature
                            title={t(
                                "features.ats.title"
                            )}
                            text={t(
                                "features.ats.text"
                            )}
                        />

                        <Feature
                            title={t(
                                "features.skills.title"
                            )}
                            text={t(
                                "features.skills.text"
                            )}
                        />

                        <Feature
                            title={t(
                                "features.ai.title"
                            )}
                            text={t(
                                "features.ai.text"
                            )}
                        />

                    </div>

                </div>

            </main>

            <footer className="app-footer">
                {t("footer")}
            </footer>

        </div>
    );
}

function Feature({ title, text }) {
    return (
        <div className="feature-card">

            <h3 className="feature-title">
                {title}
            </h3>

            <p className="feature-text">
                {text}
            </p>

        </div>
    );
}

export default App;