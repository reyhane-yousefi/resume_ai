import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import api from "../api";
import "./Login.css";

function Login() {
    const { t, i18n } = useTranslation();
    const navigate = useNavigate();

    const isPersian = i18n.language === "fa";

    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [showPassword, setShowPassword] = useState(false);

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    useEffect(() => {
        document.documentElement.lang = isPersian ? "fa" : "en";
        document.documentElement.dir = isPersian ? "rtl" : "ltr";
    }, [isPersian]);

    const changeLanguage = (language) => {
        i18n.changeLanguage(language);
        localStorage.setItem("language", language);
    };

    const handleSubmit = async (event) => {
        event.preventDefault();

        setError("");
        setLoading(true);

        try {
            const response = await api.post("/auth/login", {
                email,
                password,
            });

            const {
                access_token,
                refresh_token,
            } = response.data;

            localStorage.setItem(
                "access_token",
                access_token
            );

            if (refresh_token) {
                localStorage.setItem(
                    "refresh_token",
                    refresh_token
                );
            }

            navigate("/");
        } catch (err) {
            const detail = err?.response?.data?.detail;

            if (typeof detail === "string") {
                setError(detail);
            } else {
                setError(
                    isPersian
                        ? "ورود ناموفق بود. ایمیل و رمز عبور خود را بررسی کنید."
                        : "Login failed. Please check your email and password."
                );
            }
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="auth-page">

            <header className="auth-header">

                <Link
                    to="/"
                    className="auth-logo"
                >
                    {t("appName")}
                </Link>

                <div className="auth-header-actions">

                    <div className="language-switcher">

                        <button
                            type="button"
                            onClick={() => changeLanguage("en")}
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
                            onClick={() => changeLanguage("fa")}
                            className={
                                isPersian
                                    ? "language-button active"
                                    : "language-button"
                            }
                        >
                            فارسی
                        </button>

                    </div>

                    <Link
                        to="/register"
                        className="auth-header-link"
                    >
                        {t("auth.createAccount")}
                    </Link>

                </div>

            </header>

            <main className="auth-main">

                <div className="auth-card">

                    <div className="auth-card-header">

                        <div className="auth-badge">
                            {t("auth.welcomeBack")}
                        </div>

                        <h1>
                            {t("auth.loginTitle")}
                        </h1>
                        <p>
                            {t("auth.loginSubtitle")}
                        </p>

                    </div>

                    {error && (
                        <div className="auth-error">
                            {error}
                        </div>
                    )}

                    <form
                        onSubmit={handleSubmit}
                        className="auth-form"
                    >

                        <div className="form-group">

                            <label htmlFor="email">
                                {t("auth.email")}
                            </label>

                            <input
                                id="email"
                                type="email"
                                value={email}
                                onChange={(event) =>
                                    setEmail(event.target.value)
                                }
                                placeholder={t(
                                    "auth.emailPlaceholder"
                                )}
                                autoComplete="email"
                                required
                            />

                        </div>

                        <div className="form-group">

                            <div className="password-label-row">

                                <label htmlFor="password">
                                    {t("auth.password")}
                                </label>

                                <button
                                    type="button"
                                    className="forgot-password"
                                    onClick={() => {
                                        console.log(
                                            "Forgot password"
                                        );
                                    }}
                                >
                                    {t("auth.forgotPassword")}
                                </button>

                            </div>

                            <div className="password-input-wrapper">

                                <input
                                    id="password"
                                    type={
                                        showPassword
                                            ? "text"
                                            : "password"
                                    }
                                    value={password}
                                    onChange={(event) =>
                                        setPassword(
                                            event.target.value
                                        )
                                    }
                                    placeholder={t(
                                        "auth.passwordPlaceholder"
                                    )}
                                    autoComplete="current-password"
                                    required
                                />

                                <button
                                    type="button"
                                    className="password-toggle"
                                    onClick={() =>
                                        setShowPassword(
                                            !showPassword
                                        )
                                    }
                                    aria-label={
                                        showPassword
                                            ? t("auth.hidePassword")
                                            : t("auth.showPassword")
                                    }
                                >
                                    {showPassword ? "◉" : "○"}
                                </button>

                            </div>

                        </div>
                        <button
                            type="submit"
                            className="auth-submit"
                            disabled={loading}
                        >
                            {loading
                                ? isPersian
                                    ? "در حال ورود..."
                                    : "Signing in..."
                                : t("auth.login")}
                        </button>

                    </form>

                    <div className="auth-divider">
                        <span>
                            {t("auth.noAccount")}
                        </span>
                    </div>

                    <Link
                        to="/register"
                        className="auth-secondary-button"
                    >
                        {t("auth.createAccount")}
                    </Link>

                    <Link
                        to="/"
                        className="back-home"
                    >
                        {t("auth.backHome")}
                    </Link>

                </div>

            </main>

            <footer className="auth-footer">
                {t("footer")}
            </footer>

        </div>
    );
}

export default Login;