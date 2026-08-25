import { useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";

import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
} from "recharts";

import {
    getResumeAnalysis,
    getAnalysisStatus,
    retryResumeAnalysis,
} from "../api";

import "./resumeanalysis.css";


function ResumeAnalysis() {
    const { t, i18n } = useTranslation();

    const isPersian = i18n.language === "fa";

    const navigate = useNavigate();

    const [analysis, setAnalysis] = useState(null);
    const [analysisStatus, setAnalysisStatus] = useState(null);

    const [loading, setLoading] = useState(true);
    const [analyzing, setAnalyzing] = useState(false);

    const [error, setError] = useState("");
    const [selectedResumeId, setSelectedResumeId] =
        useState(null);

    const pollingRef = useRef(null);


    useEffect(() => {
        document.documentElement.lang =
            isPersian ? "fa" : "en";

        document.documentElement.dir =
            isPersian ? "rtl" : "ltr";
    }, [isPersian]);


    const changeLanguage = (language) => {
        i18n.changeLanguage(language);

        localStorage.setItem(
            "language",
            language
        );
    };


    useEffect(() => {
        const storedResumeId =
            localStorage.getItem(
                "selected_resume_id"
            );

        setSelectedResumeId(
            storedResumeId || null
        );
    }, []);


    const stopPolling = () => {
        if (pollingRef.current) {
            clearInterval(
                pollingRef.current
            );

            pollingRef.current = null;
        }
    };


    useEffect(() => {
        return () => {
            stopPolling();
        };
    }, []);


    const loadAnalysisResult = async (
        resumeId
    ) => {
        try {
            const analysisData =
                await getResumeAnalysis(
                    resumeId
                );

            setAnalysis(
                analysisData
            );

            return analysisData;

        } catch (requestError) {

            console.error(
                "Failed to load resume analysis:",
                requestError
            );

            return null;
        }
    };


    const loadAnalysisStatus = async (
        resumeId
    ) => {
        try {

            const statusData =
                await getAnalysisStatus(
                    resumeId
                );

            setAnalysisStatus(
                statusData
            );

            return statusData;

        } catch (requestError) {

            if (
                requestError.response?.status ===
                404
            ) {

                const pendingStatus = {
                    status: "PENDING",
                    score: 0,
                    grade: "-",
                };

                setAnalysisStatus(
                    pendingStatus
                );

                return pendingStatus;
            }

            throw requestError;
        }
    };


    const startPolling = (
        resumeId
    ) => {

        stopPolling();

        const checkStatus = async () => {

            try {

                const statusData =
                    await getAnalysisStatus(
                        resumeId
                    );

                setAnalysisStatus(
                    statusData
                );


                const currentStatus =
                    String(
                        statusData?.status ||
                        ""
                    ).toUpperCase();


                if (
                    currentStatus ===
                    "COMPLETED"
                ) {

                    stopPolling();

                    const analysisData =
                        await getResumeAnalysis(
                            resumeId
                        );

                    setAnalysis(
                        analysisData
                    );

                    setAnalyzing(
                        false
                    );

                    return;
                }


                if (
                    currentStatus ===
                    "FAILED"
                ) {

                    stopPolling();

                    setAnalyzing(
                        false
                    );

                    return;
                }

            } catch (requestError) {

                console.error(
                    "Analysis status polling error:",
                    requestError
                );
            }
        };


        checkStatus();


        pollingRef.current =
            setInterval(
                checkStatus,
                2000
            );
    };


    useEffect(() => {

        const loadAnalysis = async () => {

            const resumeId =
                localStorage.getItem(
                    "selected_resume_id"
                );


            if (!resumeId) {

                setError(
                    isPersian
                        ? "رزومه‌ای برای تحلیل انتخاب نشده است."
                        : "No resume has been selected for analysis."
                );

                setLoading(false);

                return;
            }


            try {

                setLoading(true);
                setError("");


                const statusData =
                    await loadAnalysisStatus(
                        resumeId
                    );


                const currentStatus =
                    String(
                        statusData?.status ||
                        ""
                    ).toUpperCase();


                if (
                    currentStatus ===
                    "COMPLETED"
                ) {

                    await loadAnalysisResult(
                        resumeId
                    );

                    setLoading(false);

                    return;
                }


                if (
                    currentStatus ===
                        "PROCESSING" ||
                    currentStatus ===
                        "IN_PROGRESS" ||
                    currentStatus ===
                        "RUNNING"
                ) {

                    setAnalyzing(true);

                    setLoading(false);

                    startPolling(
                        resumeId
                    );

                    return;
                }


                if (
                    currentStatus ===
                    "FAILED"
                ) {

                    setLoading(false);

                    return;
                }


                setLoading(false);

            } catch (requestError) {

                console.error(
                    "Failed to initialize resume analysis:",
                    requestError
                );


                const message =
                    requestError.response?.data?.detail;


                setError(
                    message ||
                    (
                        isPersian
                            ? "دریافت وضعیت تحلیل رزومه با خطا مواجه شد."
                            : "Failed to load resume analysis status."
                    )
                );

                setLoading(false);
            }
        };


        loadAnalysis();


        return () => {
            stopPolling();
        };

    }, [isPersian]);


    const handleAnalyzeResume = async () => {

        const resumeId =
            localStorage.getItem(
                "selected_resume_id"
            );


        if (!resumeId) {

            setError(
                isPersian
                    ? "رزومه‌ای برای تحلیل انتخاب نشده است."
                    : "No resume has been selected for analysis."
            );

            return;
        }


        try {

            setAnalyzing(true);
            setError("");


            const latestStatus =
                await getAnalysisStatus(
                    resumeId
                );


            setAnalysisStatus(
                latestStatus
            );


            const currentStatus =
                String(
                    latestStatus?.status ||
                    ""
                ).toUpperCase();


            if (
                currentStatus ===
                "COMPLETED"
            ) {

                await loadAnalysisResult(
                    resumeId
                );

                setAnalyzing(false);

                return;
            }


            if (
                currentStatus ===
                    "PROCESSING" ||
                currentStatus ===
                    "IN_PROGRESS" ||
                currentStatus ===
                    "RUNNING"
            ) {

                startPolling(
                    resumeId
                );

                return;
            }


            const result =
                await retryResumeAnalysis(
                    resumeId
                );


            if (result) {

                if (
                    result.analysis
                ) {

                    setAnalysis(
                        result.analysis
                    );
                }


                if (
                    result.status &&
                    typeof result.status ===
                        "object"
                ) {

                    setAnalysisStatus(
                        result.status
                    );
                }


                if (
                    typeof result.status ===
                    "string"
                ) {

                    setAnalysisStatus(
                        result
                    );
                }
            }


            startPolling(
                resumeId
            );

        } catch (requestError) {

            console.error(
                "Resume analysis error:",
                requestError
            );


            if (
                requestError.response?.status ===
                400
            ) {

                try {

                    const latestStatus =
                        await getAnalysisStatus(
                            resumeId
                        );


                    const latestState =
                        String(
                            latestStatus?.status ||
                            ""
                        ).toUpperCase();


                    if (
                        latestState ===
                        "COMPLETED"
                    ) {

                        setAnalysisStatus(
                            latestStatus
                        );

                        await loadAnalysisResult(
                            resumeId
                        );

                        setError("");

                        setAnalyzing(false);

                        return;
                    }

                } catch (statusError) {

                    console.error(
                        "Failed to recover analysis status:",
                        statusError
                    );
                }
            }


            const message =
                requestError.response?.data?.detail;


            setError(
                message ||
                (
                    isPersian
                        ? "شروع تحلیل رزومه با خطا مواجه شد."
                        : "Failed to start resume analysis."
                )
            );

            setAnalyzing(false);
        }
    };


    //  Normalize analysis output

    const analysisJson =
        analysis?.analysis_json || {};

    // The backend stores the actual analysis under:
    // analysis_json.summary
    // analysis_json.analysis

    const summaryData =
        analysisJson?.summary || {};

    const analysisData =
        analysisJson?.analysis || {};

    const breakdownData =
        summaryData?.breakdown || {};

    const skillsData =
        analysisData?.skills || {};

    const atsData =
        analysisData?.ats || {};


    const status =
        analysis?.status ||
        analysisStatus?.status ||
        "PENDING";


    const normalizedStatus =
        String(
            status
        ).toUpperCase();


    const grade =
        analysis?.grade ||
        summaryData?.grade ||
        analysisStatus?.grade ||
        "-";


    const resumeScore =
        typeof analysis?.score === "number"
            ? analysis.score
            : typeof analysis?.overall_score === "number"
                ? analysis.overall_score
                : typeof summaryData?.score === "number"
                    ? summaryData.score
                    : typeof analysisStatus?.score === "number"
                        ? analysisStatus.score
                        : null;


    // Skills

    const extractedSkills =
        Array.isArray(
            skillsData?.found
        )
            ? skillsData.found
            : Array.isArray(
                skillsData?.extracted
            )
                ? skillsData.extracted
                : Array.isArray(
                    skillsData?.identified
                )
                    ? skillsData.identified
                    : Array.isArray(
                        skillsData?.discovered
                    )
                        ? skillsData.discovered
                        : [];


    // ATS

    const atsScore =
        typeof atsData?.score === "number"
            ? atsData.score
            : typeof breakdownData?.ats === "number"
                ? breakdownData.ats
                : 0;


    // Top improvements

    const improvementData = [
        {
            name: isPersian ? "ATS" : "ATS",
            score: Number(
                breakdownData?.ats
            ) || 0,
        },
        {
            name: isPersian ? "ساختار" : "Structure",
            score: Number(
                breakdownData?.structure
            ) || 0,
        },
        {
            name: isPersian ? "مهارت‌ها" : "Skills",
            score: Number(
                breakdownData?.skills
            ) || 0,
        },
        {
            name: isPersian ? "تطبیق نقش" : "Role Match",
            score: Number(
                breakdownData?.role_match
            ) || 0,
        },
        {
            name: isPersian ? "کلیدواژه‌ها" : "Keywords",
            score: Number(
                breakdownData?.keywords
            ) || 0,
        },
    ];


    const normalizedImprovements =
        improvementData
            .map((item) => ({
                name: item?.name || "",
                score: Number(item?.score) || 0,
            }))
            .filter(
                (item) =>
                    item.name &&
                    Number.isFinite(item.score)
            )
            .sort(
                (a, b) =>
                    a.score - b.score
            )
            .slice(0, 3);

    const isCompleted =
        normalizedStatus ===
        "COMPLETED";


    const isFailed =
        normalizedStatus ===
        "FAILED";


    const isPending =
        normalizedStatus ===
        "PENDING";


    const isProcessing =
        normalizedStatus ===
            "PROCESSING" ||
        normalizedStatus ===
            "IN_PROGRESS" ||
        normalizedStatus ===
            "RUNNING";


    return (
        <div className="analysis-page">

            <header className="analysis-header">

                <Link
                    to="/"
                    className="analysis-logo"
                >
                    {t("appName")}
                </Link>


                <div className="analysis-header-actions">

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


                    <Link
                        to="/dashboard"
                        className="analysis-dashboard-link"
                    >
                        {isPersian
                            ? "فضای کاری من"
                            : "My Workspace"}
                    </Link>

                </div>

            </header>


            <main className="analysis-main">

                <section className="analysis-intro">

                    <h1>
                        {isPersian
                            ? "تحلیل رزومه شما"
                            : "Your Resume Analysis"}
                    </h1>


                    <p>
                        {isPersian
                            ? "در این بخش می‌توانید نتیجه تحلیل رزومه خود را مشاهده کنید."
                            : "Review the analysis results and insights from your resume."}
                    </p>

                </section>


                {loading && (
                    <section className="analysis-score-section">

                        <div className="analysis-score-card">

                            <div className="analysis-score-label">
                                {isPersian
                                    ? "وضعیت تحلیل"
                                    : "Analysis Status"}
                            </div>


                            <div className="analysis-score">
                                ...
                            </div>


                            <div className="analysis-score-status">
                                {isPersian
                                    ? "در حال دریافت نتیجه..."
                                    : "Loading analysis..."}
                            </div>

                        </div>

                    </section>
                )}


                {!loading && error && (
                    <section className="analysis-score-section">

                        <div className="analysis-score-card">

                            <div className="analysis-score-label">
                                {isPersian
                                    ? "وضعیت"
                                    : "Status"}
                            </div>


                            <div className="analysis-score">
                                —
                            </div>


                            <div className="analysis-score-status">
                                {error}
                            </div>

                        </div>

                    </section>
                )}


                {!loading && !error && (
                    <>

                        <section className="analysis-score-section">

                            <div className="analysis-score-card">

                                <div className="analysis-score-label">
                                  
                                </div>

                                {isCompleted && resumeScore !== null && (
                                    <div className="analysis-score-value">
                                        {Math.round(resumeScore)}
                                        <span>/100</span>
                                    </div>
                                )}

                                <div
                                    style={{
                                        display: "flex",
                                        alignItems: "center",
                                        justifyContent: "center",
                                        gap: "10px",
                                    }}
                                >

                                </div>


                                <div className="analysis-score-status">

                                    {isCompleted
                                        ? (
                                            <div className="analysis-completed-row">

                                                <span>
                                                    {isPersian
                                                        ?` تحلیل تکمیل شده — نمره ${grade}`
                                                        : `Analysis completed — Grade ${grade}`}
                                                </span>

                                                <button
                                                    type="button"
                                                    className="analysis-job-match-star"
                                                    title={
                                                        isPersian
                                                            ? "تطبیق رزومه با شغل"
                                                            : "Match resume with a job"
                                                    }
                                                    onClick={() => {
                                                        if (selectedResumeId) {
                                                            localStorage.setItem(
                                                                "selected_resume_id",
                                                                String(selectedResumeId)
                                                            );
                                                        }

                                                        navigate("/job-match");
                                                    }}
                                                >
                                                    ⭐
                                                </button>

                                            </div>
                                        )
                                        : isFailed
                                            ? (
                                                isPersian
                                                    ? "تحلیل با خطا مواجه شد."
                                                    : "Analysis failed."
                                            )
                                            : isProcessing
                                                ? (
                                                    <>
                                                        {isPersian
                                                            ? "تحلیل در حال انجام است..."
                                                            : "Analysis is in progress..."}

                                                        <div
                                                            style={{
                                                                marginTop: "10px",
                                                                fontSize: "28px",
                                                            }}
                                                        >
                                                            ⏳
                                                        </div>
                                                    </>
                                                )
                                                : isPending
                                                    ? (
                                                        isPersian
                                                            ? "رزومه آماده تحلیل است."
                                                            : "Resume is ready for analysis."
                                                    )
                                                    : (
                                                        isPersian
                                                            ? "رزومه آماده تحلیل است."
                                                            : "Resume is ready for analysis."
                                                    )}

                                </div>

                                {isCompleted && resumeScore !== null && (
                                    <div className="analysis-score-chart">
                                        <div
                                            className="analysis-score-chart-fill"
                                            style={{
                                                width: `${Math.min(
                                                    Math.max(
                                                        Number(resumeScore) || 0,
                                                        0
                                                    ),
                                                    100
                                                )}%`,
                                            }}
                                        />
                                    </div>
                                )}


                                {!isCompleted && (
                                    <button
                                        type="button"
                                        className="analysis-primary-button"
                                        onClick={
                                            handleAnalyzeResume
                                        }
                                        disabled={
                                            analyzing ||
                                            isProcessing
                                        }
                                    >
                                        {analyzing
                                            ? (
                                                isPersian
                                                    ? "در حال شروع تحلیل..."
                                                    : "Starting analysis..."
                                            )
                                            : isProcessing
                                                ? (
                                                    isPersian
                                                        ? "در حال تحلیل..."
                                                        : "Analyzing..."
                                                )
                                                : isFailed
                                                    ? (
                                                        isPersian
                                                            ? "تلاش مجدد تحلیل"
                                                            : "Retry Analysis"
                                                    )
                                                    : (
                                                        isPersian
                                                            ? "تحلیل رزومه"
                                                            : "Analyze Resume"
                                                    )}
                                    </button>
                                )}

                            </div>

                        </section>


                        <section className="analysis-grid">

                            <div className="analysis-card">

                                <div className="analysis-card-icon">
                                    📊
                                </div>

                                <h2>
                                    {isPersian
                                        ? "امتیاز ATS"
                                        : "ATS Score"}
                                </h2>

                                <p>
                                    {isPersian
                                        ? "میزان سازگاری رزومه شما با سیستم‌های استخدامی."
                                        : "How well your resume performs with applicant tracking systems."}
                                </p>

                                <div
                                    className="ats-score-donut"
                                    style={{
                                        "--score-angle": `${Math.min(
                                            Math.max(
                                                Number(atsScore) || 0,
                                                0
                                            ),
                                            100
                                        ) * 3.6}deg`,
                                    }}
                                >
                                    <div className="ats-score-donut-inner">
                                        <strong>
                                            {Math.round(
                                                Number(atsScore) || 0
                                            )}
                                        </strong>

                                        <span>%</span>
                                    </div>
                                </div>

                            </div>

                            <div className="analysis-card">

                                <div className="analysis-card-icon">
                                    💼
                                </div>


                                <h2>
                                    {isPersian
                                        ? "مهارت‌ها"
                                        : "Skills"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "مهارت‌های شناسایی‌شده در رزومه شما."
                                        : "Skills identified from your resume."}
                                </p>


                                <div className="analysis-empty">

                                    {extractedSkills.length > 0
                                        ? (
                                            extractedSkills.map(
                                                (
                                                    skill,
                                                    index
                                                ) => (
                                                    <div
                                                        key={
                                                            index
                                                        }
                                                    >
                                                        {typeof skill ===
                                                        "string"
                                                            ? skill
                                                            : skill?.name ||
                                                              skill?.skill ||
                                                              String(
                                                                  skill
                                                              )}
                                                    </div>
                                                )
                                            )
                                        )
                                        : (
                                            isCompleted
                                                ? (
                                                    isPersian
                                                        ? "مهارت استخراج‌شده‌ای در نتیجه تحلیل موجود نیست."
                                                        : "No extracted skills were found in the analysis result."
                                                )
                                                : (
                                                    isPersian
                                                        ? "هنوز تحلیلی وجود ندارد."
                                                        : "No analysis available yet."
                                                )
                                        )}

                                </div>

                            </div>

                            <div className="analysis-card">

                                <div className="analysis-card-icon">
                                    📈
                                </div>

                                <h2>
                                    {isPersian
                                        ? "مهم‌ترین بهبودها"
                                        : "Top Improvements"}
                                </h2>

                                <p>
                                    {isPersian
                                        ? "بخش‌هایی از رزومه که بیشترین نیاز به بهبود دارند."
                                        : "Areas of your resume that need the most improvement."}
                                </p>

                                {normalizedImprovements.length > 0 ? (
                                    <div
                                        style={{
                                            width: "100%",
                                            height: "150px",
                                            marginTop: "12px",
                                        }}
                                    >
                                        <ResponsiveContainer
                                            width="100%"
                                            height="100%"
                                        >
                                            <BarChart
                                                data={normalizedImprovements}
                                                layout="vertical"
                                                margin={{
                                                    top: 5,
                                                    right: 10,
                                                    left: 5,
                                                    bottom: 5,
                                                }}
                                            >

                                                <CartesianGrid
                                                    strokeDasharray="3 3"
                                                    horizontal={false}
                                                />

                                                <XAxis
                                                    type="number"
                                                    domain={[0, 100]}
                                                    tick={{
                                                        fontSize: 10,
                                                    }}
                                                />

                                                <YAxis
                                                    type="category"
                                                    dataKey="name"
                                                    width={75}
                                                    tick={{
                                                        fontSize: 10,
                                                    }}
                                                />

                                                <Tooltip
                                                    contentStyle={{
                                                        backgroundColor: "#1e293b",
                                                        border: "1px solid rgba(255, 255, 255, 0.1)",
                                                        borderRadius: "8px",
                                                        color: "#f8fafc",
                                                    }}
                                                    labelStyle={{
                                                        color: "#f8fafc",
                                                    }}
                                                    itemStyle={{
                                                        color: "#c4b5fd",
                                                    }}
                                                />

                                                <Bar
                                                    dataKey="score"
                                                    barSize={12}
                                                    radius={[
                                                        0,
                                                        5,
                                                        5,
                                                        0,
                                                    ]}
                                                />

                                            </BarChart>
                                        </ResponsiveContainer>
                                    </div>
                                ) : (
                                    <div className="analysis-empty">
                                        {isCompleted
                                            ? (
                                                isPersian
                                                    ? "اطلاعاتی برای نمایش بهبودهای رزومه وجود ندارد."
                                                    : "No improvement data is available."
                                            )
                                            : (
                                                isPersian
                                                    ? "پس از تکمیل تحلیل، بهبودهای رزومه نمایش داده می‌شوند."
                                                    : "Improvement insights will appear after the analysis is completed."
                                            )}
                                    </div>
                                )}

                            </div>

                        </section>

                    </>

                )}


                <section className="analysis-actions">

                    <Link
                        to="/resume"
                        className="analysis-secondary-button"
                    >
                        {isPersian
                            ? "بازگشت به رزومه"
                            : "Back to Resume"}
                    </Link>

                    <Link
                        to="/dashboard"
                        className="analysis-primary-button"
                    >
                        {isPersian
                            ? "بازگشت به فضای کاری من"
                            : "Back to My Workspace"}
                    </Link>

                </section>
                
            </main>


            <footer className="analysis-footer">
                {t("footer")}
            </footer>

        </div>
    );
}


export default ResumeAnalysis;