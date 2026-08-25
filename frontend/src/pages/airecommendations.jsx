import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";

import {
    getJobMatch,
} from "../api";

import "./airecommendations.css";


function AIRecommendations() {
    const { t, i18n } = useTranslation();

    const isPersian =
        i18n.language === "fa";


    const [jobMatch, setJobMatch] =
        useState(null);

    const [loading, setLoading] =
        useState(true);

    const [error, setError] =
        useState("");


    
    // Language
    

    useEffect(() => {
        document.documentElement.lang =
            isPersian
                ? "fa"
                : "en";

        document.documentElement.dir =
            isPersian
                ? "rtl"
                : "ltr";

    }, [isPersian]);


    const changeLanguage = (
        language
    ) => {
        i18n.changeLanguage(
            language
        );

        localStorage.setItem(
            "language",
            language
        );
    };


    // Load Job Match

    useEffect(() => {

        const loadJobMatch =
            async () => {

                try {
                    setLoading(true);
                    setError("");

                    const jobMatchId =
                        localStorage.getItem(
                            "selected_job_match_id"
                        );


                    if (!jobMatchId) {
                        setJobMatch(null);

                        setLoading(false);

                        return;
                    }


                    const data =
                        await getJobMatch(
                            jobMatchId
                        );


                    setJobMatch(
                        data
                    );

                } catch (
                    requestError
                ) {

                    setJobMatch(
                        null
                    );


                    const detail =
                        requestError?.response?.data?.detail;

                    let errorMessage = "";

                    if (typeof detail === "string") {
                        errorMessage = detail;
                    } else if (Array.isArray(detail)) {
                        errorMessage = detail
                            .map((item) => {
                                if (typeof item === "string") {
                                    return item;
                                }

                                if (
                                    item &&
                                    typeof item === "object"
                                ) {
                                    return (
                                        item.msg ||
                                        item.message ||
                                        item.detail ||
                                        ""
                                    );
                                }

                                return "";
                            })
                            .filter(Boolean)
                            .join(" | ");
                    } else if (
                        detail &&
                        typeof detail === "object"
                    ) {
                        errorMessage =
                            detail.msg ||
                            detail.message ||
                            detail.detail ||
                            "";
                    }

                    setError(
                        errorMessage ||
                        (
                            isPersian
                                ? "دریافت نتیجه تطابق شغلی با خطا مواجه شد."
                                : "Failed to load job match result."
                        )
                    );

                } finally {

                    setLoading(false);

                }

            };


        loadJobMatch();

    }, [isPersian]);


    /*
      Backend result structure
     
      result_json:
     
      {
          job: {...},
          job_analysis: {...},
          matching: {...},
          llm: {...}
      }
    
      IMPORTANT:
     
      llm is NOT inside matching.
     */


    const resultJson =
        jobMatch?.result_json ||
        {};


    const job =
        resultJson?.job ||
        {};


    const jobAnalysis =
        resultJson?.job_analysis ||
        {};


    const matching =
        resultJson?.matching ||
        {};


    const llmAnalysis =
        resultJson?.llm ||
        {};


    
    // Scores
     

    const overallScore =
        typeof jobMatch?.overall_score ===
        "number"
            ? jobMatch.overall_score
            : null;


    const skillScore =
        typeof jobMatch?.skill_score ===
        "number"
            ? jobMatch.skill_score
            : null;


    const keywordScore =
        typeof jobMatch?.keyword_score ===
        "number"
            ? jobMatch.keyword_score
            : null;


    const semanticScore =
        typeof jobMatch?.semantic_score ===
        "number"
            ? jobMatch.semantic_score
            : null;


    /*
     Result state
     
     JobMatch model currently does NOT
     contain a status column.
     
     Therefore UI state is determined from
     the actual result_json returned by
     backend.
     */


    const hasMatchingResult =
        Boolean(
            matching &&
            typeof matching ===
                "object" &&
            Object.keys(
                matching
            ).length > 0
        );


    const isCompleted =
        Boolean(
            jobMatch &&
            hasMatchingResult
        );


    const isProcessing =
        Boolean(
            jobMatch &&
            !hasMatchingResult
        );


    const isFailed =
        Boolean(
            error
        );


    // Skill gaps

    const rawSkillGaps = [
        ...(Array.isArray(matching?.skill_gaps)
            ? matching.skill_gaps
            : []),

        ...(Array.isArray(llmAnalysis?.missing_skills)
            ? llmAnalysis.missing_skills
            : []),
    ];

    const missingSkills =
        rawSkillGaps
            .map(
                (item) => {

                    if (
                        typeof item ===
                        "string"
                    ) {
                        return item;
                    }


                    if (
                        item &&
                        typeof item ===
                        "object"
                    ) {

                        return (
                            item.skill ||
                            item.name ||
                            item.title ||
                            ""
                        );

                    }


                    return "";

                }
            )
            .filter(Boolean);


    
    //  Rule Engine recommendations
     

    const rawRuleSuggestions =
        Array.isArray(
            matching?.recommendations
        )
            ? matching.recommendations
            : [];


    const normalizedRuleRecommendations =
        rawRuleSuggestions
            .map(
                (item) => {

                    if (
                        typeof item ===
                        "string"
                    ) {

                        return {
                            type: "rule",
                            priority: "medium",
                            message: item,
                        };

                    }


                    if (
                        item &&
                        typeof item ===
                        "object"
                    ) {

                        return {
                            type:
                                item.type ||
                                item.category ||
                                "rule",

                            priority:
                                item.priority ||
                                "medium",

                            message:
                                item.message ||
                                item.text ||
                                item.description ||
                                "",
                        };

                    }


                    return null;

                }
            )
            .filter(
                (item) =>
                    item &&
                    item.message
            );


    /*
     LLM recommendations
     
     IMPORTANT:
     
     Backend stores LLM result here:
     
     result_json.llm
     
     NOT:
     
     result_json.matching.llm
     */


    const rawLlmRecommendations =
        Array.isArray(
            llmAnalysis?.recommendations
        )
            ? llmAnalysis.recommendations
            : [];


    const normalizedAiRecommendations =
        rawLlmRecommendations
            .map(
                (item) => {

                    if (
                        typeof item ===
                        "string"
                    ) {

                        return {
                            type: "ai",
                            priority: "medium",
                            message: item,
                        };

                    }


                    if (
                        item &&
                        typeof item ===
                        "object"
                    ) {

                        return {
                            type: "ai",

                            priority:
                                item.priority ||
                                "medium",

                            message:
                                item.message ||
                                item.text ||
                                item.description ||
                                "",
                        };

                    }


                    return null;

                }
            )
            .filter(
                (item) =>
                    item &&
                    item.message
            );


   
    // Remove exact duplicates
    

    const uniqueByMessage =
        (items) => {

            const seen =
                new Set();


            return items.filter(
                (item) => {

                    const message =
                        String(
                            item?.message ||
                            ""
                        ).trim();


                    if (!message) {
                        return false;
                    }


                    const normalizedMessage =
                        message.toLowerCase();


                    if (
                        seen.has(
                            normalizedMessage
                        )
                    ) {
                        return false;
                    }


                    seen.add(
                        normalizedMessage
                    );


                    return true;

                }
            );

        };


    const ruleRecommendations =
        uniqueByMessage(
            normalizedRuleRecommendations
        );


    const aiRecommendations =
        uniqueByMessage(
            normalizedAiRecommendations
        );


    
    // All recommendations
    
    const allRecommendations = [
        ...ruleRecommendations,
        ...aiRecommendations,
    ];


   
    //  Priority
    
    const hasHighPriority =
        allRecommendations.some(
            (item) =>
                String(
                    item?.priority ||
                    ""
                ).toLowerCase() ===
                "high"
        );


    const hasMediumPriority =
        allRecommendations.some(
            (item) =>
                String(
                    item?.priority ||
                    ""
                ).toLowerCase() ===
                "medium"
        );


    const priorityText =
        hasHighPriority
            ? (
                isPersian
                    ? "بالا"
                    : "High"
            )
            : hasMediumPriority
                ? (
                    isPersian
                        ? "متوسط"
                        : "Medium"
                )
                : "—";


  
    //  Rule Engine improvement items
   
    const ruleImprovementItems =
        uniqueByMessage(
            [
                ...(Array.isArray(matching?.weaknesses)
                    ? matching.weaknesses.map((message) => ({
                        type: "weakness",
                        priority: "medium",
                        message,
                    }))
                    : []),

                ...ruleRecommendations,

                ...(Array.isArray(llmAnalysis?.weaknesses)
                    ? llmAnalysis.weaknesses.map((message) => ({
                        type: "ai-weakness",
                        priority: "medium",
                        message,
                    }))
                    : []),
            ]
        ).map(
            (item) =>
                item.message
        );

   
    //  AI improvement items
    
    const aiImprovementItems =
        aiRecommendations
            .map(
                (item) =>
                    item.message
            )
            .filter(Boolean);


    /*
     Strengths
     
     ReportGenerator may return strengths
     under different common structures.
     
     We normalize them here without changing
     the backend.
     */


    const rawStrengths = [
        ...(Array.isArray(matching?.strengths)
            ? matching.strengths
            : Array.isArray(matching?.strengths?.items)
                ? matching.strengths.items
                : Array.isArray(matching?.strengths?.messages)
                    ? matching.strengths.messages
                    : []),

        ...(Array.isArray(llmAnalysis?.strengths)
            ? llmAnalysis.strengths
            : []),
    ];

    const strengthItems =
        rawStrengths
            .map(
                (item) => {

                    if (
                        typeof item ===
                        "string"
                    ) {
                        return item;
                    }


                    if (
                        item &&
                        typeof item ===
                        "object"
                    ) {

                        return (
                            item.message ||
                            item.text ||
                            item.description ||
                            item.skill ||
                            item.name ||
                            ""
                        );

                    }


                    return "";

                }
            )
            .filter(Boolean);


    
    //  Job information
  

    const jobTitle =
        job?.title ||
        (
            isPersian
                ? "موقعیت شغلی"
                : "Job Opportunity"
        );


    const companyName =
        job?.company ||
        "";


    const jobUrl =
        job?.url ||
        "";



    // Score formatter
    
    const formatScore =
        (score) => {

            if (
                score === null ||
                score === undefined
            ) {
                return "—";
            }


            const numericScore =
                Number(score);


            if (
                Number.isNaN(
                    numericScore
                )
            ) {
                return "—";
            }


            return `${Math.round(
                numericScore
            )}%`;

        };


    
    // Render
    

    return (
        <div className="recommendations-page">

            <header className="recommendations-header">

                <Link
                    to="/"
                    className="recommendations-logo"
                >
                    {t("appName")}
                </Link>


                <div className="recommendations-header-actions">

                    <div className="language-switcher">

                        <button
                            type="button"
                            onClick={() =>
                                changeLanguage(
                                    "en"
                                )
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
                                changeLanguage(
                                    "fa"
                                )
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
                        className="recommendations-dashboard-link"
                    >
                        {isPersian
                            ? "فضای کاری من"
                            : "My Workspace"}
                    </Link>

                </div>

            </header>


            <main className="recommendations-main">

                <section className="recommendations-intro">

                    <h1>
                        {isPersian
                            ? "پیشنهادهای هوشمند برای رزومه شما"
                            : "Smart Recommendations for Your Resume"}
                    </h1>


                    <p>
                        {isPersian
                            ? "پیشنهادهای شخصی‌سازی‌شده برای بهبود رزومه و افزایش شانس استخدام."
                            : "Personalized suggestions to improve your resume and increase your chances of getting hired."}
                    </p>

                </section>


                {loading && (

                    <section className="recommendations-summary">

                        <div className="recommendations-summary-card">

                            <div className="recommendations-summary-icon">
                                ⏳
                            </div>


                            <div>

                                <span>
                                    {isPersian
                                        ? "وضعیت پیشنهادها"
                                        : "Recommendation Status"}
                                </span>


                                <strong>
                                    {isPersian
                                        ? "در حال دریافت..."
                                        : "Loading..."}
                                </strong>

                            </div>

                        </div>

                    </section>

                )}


                {!loading &&
                    !error &&
                    isProcessing && (

                        <section className="recommendations-summary">

                            <div className="recommendations-summary-card">

                                <div className="recommendations-summary-icon">
                                    ⏳
                                </div>


                                <div>

                                    <span>
                                        {isPersian
                                            ? "وضعیت تحلیل"
                                            : "Analysis Status"}
                                    </span>


                                    <strong>
                                        {isPersian
                                            ? "در حال تحلیل..."
                                            : "Analysis in progress..."}
                                    </strong>

                                </div>

                            </div>

                        </section>

                    )}


                {!loading &&
                    !error &&
                    isCompleted && (

                    <>

                        <section className="recommendations-summary">

                            <div className="recommendations-summary-card">

                                <div className="recommendations-summary-icon">
                                    ✨
                                </div>


                                <div>

                                    <span>
                                        {isPersian
                                            ? "وضعیت پیشنهادها"
                                            : "Recommendation Status"}
                                    </span>


                                    <strong>
                                        {isPersian
                                            ? "آماده"
                                            : "Ready"}
                                    </strong>

                                </div>

                            </div>


                            <div className="recommendations-summary-card">

                                <div className="recommendations-summary-icon">
                                    🎯
                                </div>


                                <div>

                                    <span>
                                        {isPersian
                                            ? "امتیاز کلی تطابق"
                                            : "Overall Match"}
                                    </span>


                                    <strong>
                                        {formatScore(
                                            overallScore
                                        )}
                                    </strong>

                                </div>

                            </div>


                            <div className="recommendations-summary-card">

                                <div className="recommendations-summary-icon">
                                    📈
                                </div>


                                <div>

                                    <span>
                                        {isPersian
                                            ? "اولویت بهبود"
                                            : "Improvement Priority"}
                                    </span>


                                    <strong>
                                        {priorityText}
                                    </strong>

                                </div>

                            </div>

                        </section>


                        <section className="recommendations-grid">

                            <div className="recommendation-card">

                                <div className="recommendation-card-icon">
                                    💪
                                </div>


                                <h2>
                                    {isPersian
                                        ? "نقاط قوت"
                                        : "Strengths"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "نقاط قوت شناسایی‌شده در تطبیق رزومه با موقعیت شغلی."
                                        : "Strengths identified from the job matching analysis."}
                                </p>


                                <div className="recommendation-empty">

                                    {strengthItems.length >
                                    0
                                        ? strengthItems.map(
                                            (
                                                item,
                                                index
                                            ) => (

                                                <div
                                                    key={
                                                        `strength-${index}`
                                                    }
                                                >
                                                    {
                                                        item
                                                    }
                                                </div>

                                            )
                                        )
                                        : (
                                            isPersian
                                                ? "اطلاعاتی برای نمایش وجود ندارد."
                                                : "No strength data available."
                                        )}

                                </div>

                            </div>


                            <div className="recommendation-card">

                                <div className="recommendation-card-icon">
                                    ⚠️
                                </div>


                                <h2>
                                    {isPersian
                                        ? "موارد قابل بهبود"
                                        : "Areas to Improve"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "مواردی که می‌توانند تطابق رزومه شما را بهتر کنند."
                                        : "Areas that could improve your resume match."}
                                </p>


                                <div className="recommendation-empty">

                                    {ruleImprovementItems.length >
                                    0
                                        ? ruleImprovementItems.map(
                                            (
                                                item,
                                                index
                                            ) => (

                                                <div
                                                    key={
                                                        `improvement-${index}`
                                                    }
                                                >
                                                    {
                                                        item
                                                    }
                                                </div>

                                            )
                                        )
                                        : (
                                            isPersian
                                                ? "مورد قابل بهبودی از تحلیل دریافت نشد."
                                                : "No specific improvement issues were returned by the analysis."
                                        )}

                                </div>

                            </div>


                            <div className="recommendation-card">

                                <div className="recommendation-card-icon">
                                    🛠
                                </div>


                                <h2>
                                    {isPersian
                                        ? "مهارت‌های پیشنهادی"
                                        : "Suggested Skills"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "مهارت‌هایی که می‌توانند تطابق رزومه شما با شغل هدف را افزایش دهند."
                                        : "Skills that could improve your resume's match with your target role."}
                                </p>


                                <div className="recommendation-empty">

                                    {missingSkills.length >
                                    0
                                        ? missingSkills.map(
                                            (
                                                skill,
                                                index
                                            ) => (

                                                <div
                                                    key={
                                                        `skill-${index}`
                                                    }
                                                >
                                                    {
                                                        skill
                                                    }
                                                </div>

                                            )
                                        )
                                        : (
                                            isPersian
                                                ? "مهارت پیشنهادی وجود ندارد."
                                                : "No suggested skills found."
                                        )}

                                </div>

                            </div>

                        </section>


                        <section className="recommendations-improvement">

                            <div className="recommendations-section-header">

                                <h2>
                                    {isPersian
                                        ? "بهبودهای پیشنهادی رزومه"
                                        : "Suggested Resume Improvements"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "پیشنهادهای دقیق هوش مصنوعی برای بهتر شدن رزومه شما."
                                        : "Detailed AI suggestions for improving your resume."}
                                </p>

                            </div>


                            <div className="recommendation-large-card">

                                <div className="recommendation-large-icon">
                                    📝
                                </div>


                                <div>

                                    <h3>

                                        {aiImprovementItems.length >
                                        0
                                            ? (
                                                isPersian
                                                    ? "پیشنهادهای هوش مصنوعی"
                                                    : "AI Recommendations"
                                            )
                                            : (
                                                isPersian
                                                    ? "هنوز پیشنهادی ایجاد نشده است"
                                                    : "No AI recommendations generated yet"
                                            )}

                                    </h3>


                                    <p>

                                        {aiImprovementItems.length >
                                        0
                                            ? (
                                                isPersian
                                                    ? `${aiImprovementItems.length} پیشنهاد هوش مصنوعی برای بهبود رزومه شناسایی شد.`
                                                    : `${aiImprovementItems.length} AI recommendations were identified for improving your resume.`
                                            )
                                            : (
                                                isPersian
                                                    ? "پیشنهاد مشخصی از تحلیل هوش مصنوعی دریافت نشد."
                                                    : "No specific AI recommendations were returned by the analysis."
                                            )}

                                    </p>


                                    {aiImprovementItems.length >
                                    0 && (

                                        <div>

                                            {aiImprovementItems.map(
                                                (
                                                    item,
                                                    index
                                                ) => (

                                                    <div
                                                        key={
                                                            `ai-large-${index}`
                                                        }
                                                    >
                                                        {
                                                            item
                                                        }
                                                    </div>

                                                )
                                            )}

                                        </div>

                                    )}

                                </div>

                            </div>

                        </section>


                        <section className="recommendations-scores">

                            <div className="recommendations-section-header">

                                <h2>
                                    {isPersian
                                        ? "جزئیات امتیاز تطابق"
                                        : "Match Score Details"}
                                </h2>


                                <p>
                                    {isPersian
                                        ? "جزئیات امتیازهای محاسبه‌شده برای این موقعیت شغلی."
                                        : "Detailed scores calculated for this job opportunity."}
                                </p>

                            </div>


                            <div className="recommendations-grid">

                                <div className="recommendation-card">

                                    <div className="recommendation-card-icon">
                                        🎯
                                    </div>


                                    <h2>
                                        {isPersian
                                            ? "امتیاز مهارت"
                                            : "Skill Score"}
                                    </h2>


                                    <strong>
                                        {formatScore(
                                            skillScore
                                        )}
                                    </strong>

                                </div>


                                <div className="recommendation-card">

                                    <div className="recommendation-card-icon">
                                        🔑
                                    </div>


                                    <h2>
                                        {isPersian
                                            ? "امتیاز کلیدواژه"
                                            : "Keyword Score"}
                                    </h2>


                                    <strong>
                                        {formatScore(
                                            keywordScore
                                        )}
                                    </strong>

                                </div>


                                <div className="recommendation-card">

                                    <div className="recommendation-card-icon">
                                        🧠
                                    </div>


                                    <h2>
                                        {isPersian
                                            ? "امتیاز معنایی"
                                            : "Semantic Score"}
                                    </h2>


                                    <strong>
                                        {formatScore(
                                            semanticScore
                                        )}
                                    </strong>

                                </div>

                            </div>

                        </section>


                        {jobTitle && (

                            <section className="recommendations-job-info">

                                <div className="recommendations-section-header">

                                    <h2>
                                        {isPersian
                                            ? "موقعیت شغلی"
                                            : "Job Opportunity"}
                                    </h2>

                                </div>


                                <div className="recommendation-large-card">

                                    <div className="recommendation-large-icon">
                                        💼
                                    </div>


                                    <div>

                                        <h3>
                                            {
                                                jobTitle
                                            }
                                        </h3>


                                        {companyName && (

                                            <p>
                                                {
                                                    companyName
                                                }
                                            </p>

                                        )}


                                        {jobUrl && (

                                            <a
                                                href={
                                                    jobUrl
                                                }
                                                target="_blank"
                                                rel="noreferrer"
                                            >
                                                {
                                                    jobUrl
                                                }
                                            </a>

                                        )}

                                    </div>

                                </div>

                            </section>

                        )}

                    </>

                )}


                {!loading &&
                    !error &&
                    !jobMatch && (

                        <section className="recommendations-summary">

                            <div className="recommendations-summary-card">

                                <div className="recommendations-summary-icon">
                                    ⏳
                                </div>


                                <div>

                                    <span>
                                        {isPersian
                                            ? "وضعیت پیشنهادها"
                                            : "Recommendation Status"}
                                    </span>


                                    <strong>
                                        {isPersian
                                            ? "نتیجه‌ای برای نمایش وجود ندارد."
                                            : "No job match result available."}
                                    </strong>

                                </div>

                            </div>

                        </section>

                    )}


                {error && (

                    <section className="recommendations-summary">

                        <div className="recommendations-summary-card">

                            <div className="recommendations-summary-icon">
                                ⚠️
                            </div>


                            <div>

                                <span>
                                    {isPersian
                                        ? "خطا"
                                        : "Error"}
                                </span>


                                <strong>
                                    {error}
                                </strong>

                            </div>

                        </div>

                    </section>

                )}


                <section className="recommendations-actions">

                    <Link
                        to="/resume-analysis"
                        className="recommendations-secondary-button"
                    >
                        {isPersian
                            ? "مشاهده تحلیل رزومه"
                            : "View Resume Analysis"}
                    </Link>


                    <Link
                        to="/job-match"
                        className="recommendations-primary-button"
                    >
                        {isPersian
                            ? "بازگشت به تطبیق شغل"
                            : "Back to Job Match"}
                    </Link>

                </section>

            </main>


            <footer className="recommendations-footer">
                {t("footer")}
            </footer>

        </div>
    );
}


export default AIRecommendations;