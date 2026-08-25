import i18n from "i18next";
import { initReactI18next } from "react-i18next";

const resources = {
    en: {
        translation: {
            appName: "Resume AI",

            home: {
                badge: "AI-Powered Resume Analysis",

                titleLine1: "Build a stronger resume.",
                titleLine2: "Get a smarter score.",

                description:
                    "Analyze your resume with ATS, skills, experience, role matching and AI-powered recommendations.",

                login: "Login",
                register: "Sign Up",
                getStarted: "Get Started",
                signIn: "Sign In",
            },

            features: {
                ats: {
                    title: "ATS Analysis",
                    text:
                        "Check compatibility with applicant tracking systems.",
                },

                skills: {
                    title: "Skill Matching",
                    text:
                        "Compare your skills with the target job role.",
                },

                ai: {
                    title: "AI Insights",
                    text:
                        "Get practical recommendations to improve your resume.",
                },
            },

            footer: "Resume AI © 2026",
        
            auth: {
                welcomeBack: "Welcome back",
                loginTitle: "Sign in to Resume AI",
                loginSubtitle:
                    "Continue improving your resume with AI-powered insights.",

                registerTitle: "Create your Resume AI account",
                registerSubtitle:
                    "Start improving your resume with AI-powered insights.",

                email: "Email address",
                emailPlaceholder: "Enter your email",

                password: "Password",
                passwordPlaceholder: "Enter your password",

                confirmPassword: "Confirm password",
                confirmPasswordPlaceholder:
                    "Re-enter your password",

                forgotPassword: "Forgot password?",

                login: "Sign In",
                createAccount: "Create account",

                noAccount: "Don't have an account?",
                alreadyAccount: "Already have an account?",

                backHome: "Back to home",

                showPassword: "Show password",
                hidePassword: "Hide password",

                creatingAccount: "Creating account...",

                passwordMismatch:
                    "Passwords do not match.",

                registerError:
                    "Registration failed. Please try again.",
            },
        },
    },

    fa: {
        translation: {
            appName: "رزومه AI",

            home: {
                badge: "تحلیل رزومه با هوش مصنوعی",

                titleLine1: "یک رزومه قوی‌تر بسازید.",
                titleLine2: "امتیاز هوشمندتری بگیرید.",

                description:
                    "رزومه خود را از نظر ATS، مهارت‌ها، تجربه، تطابق با موقعیت شغلی و پیشنهادهای هوش مصنوعی تحلیل کنید.",

                login: "ورود",
                register: "ثبت‌نام",
                getStarted: "شروع کنید",
                signIn: "ورود به حساب",
            },

            features: {
                ats: {
                    title: "تحلیل ATS",
                    text:
                        "سازگاری رزومه خود را با سیستم‌های ردیابی متقاضی بررسی کنید.",
                },

                skills: {
                    title: "تطبیق مهارت‌ها",
                    text:
                        "مهارت‌های خود را با موقعیت شغلی موردنظر مقایسه کنید.",
                },

                ai: {
                    title: "تحلیل هوش مصنوعی",
                    text:
                        "پیشنهادهای کاربردی برای بهبود رزومه خود دریافت کنید.",
                },
            },

            footer: "رزومه AI © ۲۰۲۶",
            auth: {
                welcomeBack: "خوش آمدید",
                loginTitle: "ورود به رزومه AI",
                loginSubtitle:
                    "به بهبود رزومه خود با کمک تحلیل‌های هوش مصنوعی ادامه دهید.",

                registerTitle: "ساخت حساب رزومه AI",
                registerSubtitle:
                    "با کمک هوش مصنوعی رزومه خود را بهتر کنید.",

                email: "آدرس ایمیل",
                emailPlaceholder: "ایمیل خود را وارد کنید",

                password: "رمز عبور",
                passwordPlaceholder: "رمز عبور خود را وارد کنید",

                confirmPassword: "تکرار رمز عبور",
                confirmPasswordPlaceholder:
                    "رمز عبور خود را دوباره وارد کنید",

                forgotPassword: "رمز عبور را فراموش کرده‌اید؟",

                login: "ورود",
                createAccount: "ساخت حساب",

                noAccount: "حساب کاربری ندارید؟",
                alreadyAccount: "قبلاً حساب ساخته‌اید؟",

                backHome: "بازگشت به صفحه اصلی",

                showPassword: "نمایش رمز عبور",
                hidePassword: "مخفی کردن رمز عبور",

                creatingAccount: "در حال ساخت حساب...",

                passwordMismatch:
                    "رمزهای عبور با یکدیگر مطابقت ندارند.",

                registerError:
                    "ثبت‌نام انجام نشد. دوباره تلاش کنید.",
            },
        },
    },
};

const savedLanguage =
    localStorage.getItem("language") || "en";

i18n
    .use(initReactI18next)
    .init({
        resources,
        lng: savedLanguage,
        fallbackLng: "en",
        interpolation: {
            escapeValue: false,
        },
    });

export default i18n;


