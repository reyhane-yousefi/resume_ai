import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { registerUser } from "../api";
import "./Register.css";

function Register() {
const { t, i18n } = useTranslation();
const navigate = useNavigate();

const isPersian = i18n.language === "fa";

const [email, setEmail] = useState("");
const [password, setPassword] = useState("");
const [confirmPassword, setConfirmPassword] = useState("");
const [showPassword, setShowPassword] = useState(false);
const [showConfirmPassword, setShowConfirmPassword] = useState(false);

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

    if (password !== confirmPassword) {
        setError(t("auth.passwordMismatch"));
        return;
    }

    setLoading(true);

    try {
        await registerUser({
            email,
            password,
        });
            
        navigate("/login");
    } catch (err) {
        const detail = err?.response?.data?.detail;

        if (typeof detail === "string") {
            setError(detail);
        } else {
            setError(t("auth.registerError"));
        }
    } finally {
        setLoading(false);
    }
};

return (
    <div className="auth-page">

        <header className="auth-header">

            <Link to="/" className="auth-logo">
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
                    to="/login"
                    className="auth-header-link"
                >
                    {t("auth.login")}
                </Link>

            </div>

        </header>

        <main className="auth-main">

            <div className="auth-card">

                <div className="auth-card-header">

                    <div className="auth-badge">
                        {t("auth.createAccount")}
                    </div>

                    <h1>
                        {t("auth.registerTitle")}
                    </h1>

                    <p>
                        {t("auth.registerSubtitle")}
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

                        <label htmlFor="password">
                            {t("auth.password")}
                        </label>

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
                                autoComplete="new-password"
                                required
                                minLength={6}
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
                                        ? t(
                                            "auth.hidePassword"
                                        )
                                        : t(
                                            "auth.showPassword"
                                        )
                                }
                            >
                                {showPassword ? "◉" : "○"}
                            </button>

                        </div>

                    </div>

                    <div className="form-group">

                        <label htmlFor="confirmPassword">
                            {t("auth.confirmPassword")}
                        </label>

                        <div className="password-input-wrapper">

                            <input
                                id="confirmPassword"
                                type={
                                    showConfirmPassword
                                        ? "text"
                                        : "password"
                                }
                                value={confirmPassword}
                                onChange={(event) =>
                                    setConfirmPassword(
                                        event.target.value
                                    )
                                }
                                placeholder={t(
                                    "auth.confirmPasswordPlaceholder"
                                )}
                                autoComplete="new-password"
                                required
                                minLength={6}
                            />
                            <button
                                type="button"
                                className="password-toggle"
                                onClick={() =>
                                    setShowConfirmPassword(
                                        !showConfirmPassword
                                    )
                                }
                                aria-label={
                                    showConfirmPassword
                                        ? t(
                                            "auth.hidePassword"
                                        )
                                        : t(
                                            "auth.showPassword"
                                        )
                                }
                            >
                                {showConfirmPassword ? "◉" : "○"}
                            </button>

                        </div>

                    </div>

                    <button
                        type="submit"
                        className="auth-submit"
                        disabled={loading}
                    >
                        {loading
                            ? t("auth.creatingAccount")
                            : t("auth.createAccount")}
                    </button>

                </form>

                <div className="auth-divider">
                    <span>
                        {t("auth.alreadyAccount")}
                    </span>
                </div>

                <Link
                    to="/login"
                    className="auth-secondary-button"
                >
                    {t("auth.login")}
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

export default Register;