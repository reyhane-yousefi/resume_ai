import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";

import {
    matchResumeWithJob,
    getMyResumes,
} from "../api.js";

import "./jobmatch.css";


function JobMatch() {
    const { t, i18n } = useTranslation();
    const navigate = useNavigate();

    const isPersian = i18n.language === "fa";

    const [resumes, setResumes] = useState([]);
    const [selectedResumeId, setSelectedResumeId] = useState("");

    const [jobs, setJobs] = useState([]);

    const [showAddJob, setShowAddJob] = useState(false);
    const [jobUrl, setJobUrl] = useState("");

    const [isLoadingResumes, setIsLoadingResumes] = useState(true);
    const [isMatching, setIsMatching] = useState(false);

    const [error, setError] = useState("");


    useEffect(() => {
        document.documentElement.lang =
            isPersian ? "fa" : "en";

        document.documentElement.dir =
            isPersian ? "rtl" : "ltr";
    }, [isPersian]);


    // Load resumes
    useEffect(() => {
        const loadResumes = async () => {
            try {
                setIsLoadingResumes(true);
                setError("");

                const data = await getMyResumes();

                const normalizedResumes =
                    Array.isArray(data) ? data : [];

                setResumes(normalizedResumes);

                const savedResumeId =
                    localStorage.getItem(
                        "selected_resume_id"
                    );

                if (savedResumeId) {
                    const exists =
                        normalizedResumes.some(
                            (resume) =>
                                String(resume.id) ===
                                String(savedResumeId)
                        );

                    if (exists) {
                        setSelectedResumeId(
                            String(savedResumeId)
                        );
                    } else if (
                        normalizedResumes.length > 0
                    ) {
                        setSelectedResumeId(
                            String(
                                normalizedResumes[0].id
                            )
                        );
                    }
                } else if (
                    normalizedResumes.length > 0
                ) {
                    setSelectedResumeId(
                        String(
                            normalizedResumes[0].id
                        )
                    );
                }

            } catch (err) {
                console.error(
                    "Failed to load resumes:",
                    err
                );

                setError(
                    isPersian
                        ? "دریافت رزومه‌ها انجام نشد."
                        : "Failed to load resumes."
                );

            } finally {
                setIsLoadingResumes(false);
            }
        };

        loadResumes();
    }, [isPersian]);


    // Change language
    const changeLanguage = (language) => {
        i18n.changeLanguage(language);

        localStorage.setItem(
            "language",
            language
        );
    };


    // Change resume
    const handleResumeChange = (event) => {
        const resumeId = event.target.value;

        setSelectedResumeId(resumeId);

        if (resumeId) {
            localStorage.setItem(
                "selected_resume_id",
                resumeId
            );

            localStorage.setItem(
                "latest_resume_id",
                resumeId
            );
        }
    };


    // Match resume
    const handleAddJob = async (event) => {
        event.preventDefault();

        setError("");

        if (!jobUrl.trim()) {
            setError(
                isPersian
                    ? "لطفاً لینک موقعیت شغلی را وارد کنید."
                    : "Please enter a job posting URL."
            );

            return;
        }

        if (!selectedResumeId) {
            setError(
                isPersian
                    ? "لطفاً ابتدا یک رزومه انتخاب کنید."
                    : "Please select a resume first."
            );

            return;
        }

        try {
            setIsMatching(true);

            const result =
                await matchResumeWithJob(
                    selectedResumeId,
                    jobUrl.trim()
                );

            if (!result?.id) {
                throw new Error(
                    isPersian
                        ? "شناسه نتیجه تطابق از سرور دریافت نشد."
                        : "Job match ID was not returned by the server."
                );
            }

            // Save match ID
            localStorage.setItem(
                "selected_job_match_id",
                String(result.id)
            );

            localStorage.setItem(
                "latest_job_match_id",
                String(result.id)
            );

            // Save resume ID
            localStorage.setItem(
                "selected_resume_id",
                String(selectedResumeId)
            );

            localStorage.setItem(
                "latest_resume_id",
                String(selectedResumeId)
            );

            const job =
                result?.result_json?.job || {};

            const newJob = {
                id: result.id,

                jobId:
                    result?.job_id ??
                    job?.id ??
                    null,

                title:
                    job?.title ||
                    (
                        isPersian
                            ? "موقعیت شغلی"
                            : "Job Opportunity"
                    ),

                company:
                    job?.company || "",

                url:
                    job?.url ||
                    jobUrl.trim(),

                overall_score:
                    result?.overall_score ?? null,

                skill_score:
                    result?.skill_score ?? null,

                keyword_score:
                    result?.keyword_score ?? null,

                semantic_score:
                    result?.semantic_score ?? null,

                matchResult: result,
            };

            setJobs((currentJobs) => [
                newJob,
                ...currentJobs,
            ]);

            setJobUrl("");
            setShowAddJob(false);

            // Open result page
            navigate(
                "/ai-recommendations"
            );

        } catch (err) {
            console.error(
                "Failed to create job match:",
                err
            );

            const backendDetail =
                err?.response?.data?.detail;

            let readableError =
                isPersian
                    ? "بررسی موقعیت شغلی انجام نشد."
                    : "Job matching failed.";

            if (Array.isArray(backendDetail)) {
                readableError =
                    backendDetail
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
                                    "Validation error"
                                );
                            }

                            return String(item);
                        })
                        .join(" ");
            } else if (
                typeof backendDetail === "string"
            ) {
                readableError = backendDetail;
            } else if (
                err?.message
            ) {
                readableError = err.message;
            }

            setError(readableError);

        } finally {
            setIsMatching(false);
        }
    };


    // Match status
    const getMatchStatus = (score) => {
        if (
            score === null ||
            score === undefined
        ) {
            return {
                label: isPersian
                    ? "در انتظار تحلیل"
                    : "Waiting",

                className: "waiting",
            };
        }

        if (score >= 80) {
            return {
                label: isPersian
                    ? "مچ عالی"
                    : "Strong Match",

                className: "strong",
            };
        }

        if (score >= 60) {
            return {
                label: isPersian
                    ? "مچ متوسط"
                    : "Moderate Match",

                className: "moderate",
            };
        }

        return {
            label: isPersian
                ? "مچ ضعیف"
                : "Weak Match",

            className: "weak",
        };
    };


    // View result
    const handleViewJob = (job) => {
        if (!job?.id) {
            setError(
                isPersian
                    ? "شناسه نتیجه تطابق معتبر نیست."
                    : "Invalid job match ID."
            );

            return;
        }

        localStorage.setItem(
            "selected_job_match_id",
            String(job.id)
        );

        localStorage.setItem(
            "latest_job_match_id",
            String(job.id)
        );

        const resumeId =
            job?.matchResult?.resume_id ??
            job?.resumeId ??
            selectedResumeId;

        if (resumeId) {
            localStorage.setItem(
                "selected_resume_id",
                String(resumeId)
            );

            localStorage.setItem(
                "latest_resume_id",
                String(resumeId)
            );
}

        navigate(
            "/ai-recommendations"
        );
    };


    const selectedResume =
        resumes.find(
            (resume) =>
                String(resume.id) ===
                String(selectedResumeId)
        );


    return (
        <div className="job-match-page">

            <header className="job-match-header">

                <Link
                    to="/"
                    className="job-match-logo"
                >
                    {t("appName")}
                </Link>

                <div className="job-match-header-actions">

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
                        className="job-match-workspace-link"
                    >
                        {isPersian
                            ? "فضای کاری من"
                            : "My Workspace"}
                    </Link>

                </div>

            </header>


            <main className="job-match-main">

                <section className="job-match-hero">

                    <div className="job-match-hero-content">

                        <h1>
                            {isPersian
                                ? "رزومه خود را با فرصت‌های شغلی مقایسه کنید"
                                : "Match your resume with job opportunities"}
                        </h1>

                        <p>
                            {isPersian
                                ? "یک موقعیت شغلی اضافه کنید تا میزان تطابق رزومه شما با آن بررسی شود."
                                : "Add a job posting to see how well your resume matches the opportunity."}
                        </p>

                    </div>


                </section>


                {showAddJob && (

                    <section className="job-match-add-card">

                        <div className="job-match-add-header">

                            <div>

                                <h2>
                                    {isPersian
                                        ? "افزودن موقعیت شغلی"
                                        : "Add New Job"}
                                </h2>

                                <p>
                                    {isPersian
                                        ? "لینک آگهی شغلی را وارد کنید."
                                        : "Paste the URL of the job posting below."}
                                </p>

                            </div>

                            <button
                                type="button"
                                className="job-match-close-button"
                                onClick={() =>
                                    setShowAddJob(false)
                                }
                            >
                                ×
                            </button>

                        </div>


                        <form
                            onSubmit={handleAddJob}
                            className="job-match-form"
                        >

                            <div className="job-match-form-group">

                                <label htmlFor="job-url">
                                    {isPersian
                                        ? "لینک موقعیت شغلی"
                                        : "Job Posting URL"}
                                </label>

                                <input
                                    id="job-url"
                                    type="url"
                                    value={jobUrl}
                                    onChange={(event) =>
                                        setJobUrl(
                                            event.target.value
                                        )
                                    }
                                    placeholder="https://example.com/job..."
                                    required
                                />

                            </div>


                            <div className="job-match-form-group">

                                <label htmlFor="resume-select">
                                    {isPersian
                                        ? "رزومه برای تحلیل"
                                        : "Resume to analyze"}
                                </label>

                                {isLoadingResumes ? (

                                    <div className="job-match-loading">
                                        {isPersian
                                            ? "در حال دریافت رزومه‌ها..."
                                            : "Loading resumes..."}
                                    </div>

                                ) : resumes.length === 0 ? (

                                    <div className="job-match-no-resume">

                                        <span>
                                            {isPersian
                                                ? "هنوز رزومه‌ای ندارید."
                                                : "You don't have any resumes yet."}
                                        </span>

                                        <Link
                                            to="/resume"
                                            className="job-match-upload-link"
                                        >
                                            {isPersian
                                                ? "آپلود رزومه"
                                                : "Upload Resume"}
                                        </Link>

                                    </div>

                                ) : (

                                    <select
                                        id="resume-select"
                                        value={
                                            selectedResumeId
                                        }
                                        onChange={
                                            handleResumeChange
                                        }
                                    >

                                        {resumes.map(
                                            (resume) => (

                                                <option
                                                    key={
                                                        resume.id
                                                    }
                                                    value={
                                                        resume.id
                                                    }
                                                >
                                                    {
                                                        resume.title
                                                    }
                                                </option>

                                            )
                                        )}

                                    </select>

                                )}

                            </div>


                            {selectedResume && (

                                <div className="job-match-selected-resume">

                                    <span className="job-match-selected-icon">
                                        📄
                                    </span>

                                    <div>

                                        <strong>
                                            {
                                                selectedResume.title
                                            }
                                        </strong>

                                        <span>
                                            {isPersian
                                                ? "رزومه انتخاب‌شده برای تحلیل"
                                                : "Selected resume for matching"}
                                        </span>

                                    </div>

                                </div>

                            )}


                            <div className="job-match-form-actions">

                                <button
                                    type="button"
                                    className="job-match-cancel-button"
                                    onClick={() =>
                                        setShowAddJob(false)
                                    }
                                >
                                    {isPersian
                                        ? "لغو"
                                        : "Cancel"}
                                </button>

                                <button
                                    type="submit"
                                    className="job-match-submit-button"
                                    disabled={
                                        isMatching ||
                                        resumes.length === 0
                                    }
                                >
                                    {isMatching
                                        ? (
                                            isPersian
                                                ? "در حال بررسی..."
                                                : "Matching..."
                                        )
                                        : (
                                            isPersian
                                                ? "بررسی تطابق"
                                                : "Match Job"
                                        )}
                                </button>

                            </div>

                        </form>

                    </section>

                )}


                {error && (

                    <div
                        className="job-match-error"
                        role="alert"
                    >
                        {error}
                    </div>

                )}


                <section className="job-match-jobs-section">

                    <div className="job-match-section-header">

                        <div>

                            <h2>
                                {isPersian
                                    ? "موقعیت‌های شغلی من"
                                    : "My Jobs"}
                            </h2>

                            <p>
                                {isPersian
                                    ? "فرصت‌های شغلی که برای تطبیق بررسی کرده‌اید."
                                    : "Job opportunities you've added for matching."}
                            </p>

                        </div>

                        <button
                            type="button"
                            className="job-match-add-button"
                            onClick={() =>
                                setShowAddJob((current) => !current)
                            }
                        >
                            <span>+</span>

                            {isPersian
                                ? "افزودن شغل جدید"
                                : "Add New Job"}
                        </button>


                        {jobs.length > 0 && (

                            <span className="job-match-job-count">
                                {jobs.length}{" "}
                                {isPersian
                                    ? "شغل"
                                    : jobs.length === 1
                                        ? "job"
                                        : "jobs"}
                            </span>

                        )}

                    </div>


                    {jobs.length === 0 ? (

                        <div className="job-match-empty">

                            <div className="job-match-empty-icon">
                                ✦
                            </div>

                            <h3>
                                {isPersian
                                    ? "هنوز شغلی اضافه نکرده‌اید"
                                    : "No jobs added yet"}
                            </h3>

                            <p>
                                {isPersian
                                    ? "اولین موقعیت شغلی خود را اضافه کنید تا میزان تطابق آن با رزومه‌تان را ببینید."
                                    : "Add your first job posting to see how well it matches your resume."}
                            </p>

                            <button
                                type="button"
                                className="job-match-empty-button"
                                onClick={() =>
                                    setShowAddJob(true)
                                }
                            >
                                +{" "}
                                {isPersian
                                    ? "افزودن شغل جدید"
                                    : "Add New Job"}
                            </button>

                        </div>

                    ) : (

                        <div className="job-match-list">

                            {jobs.map((job) => {

                                const status =
                                    getMatchStatus(
                                        job.overall_score
                                    );

                                return (

                                    <article
                                        key={job.id}
                                        className="job-match-job-card"
                                    >

                                        <div className="job-match-job-main">

                                            <div className="job-match-job-icon">
                                                💼
                                            </div>

                                            <div className="job-match-job-info">

                                                <h3>
                                                    {job.title}
                                                </h3>

                                                <p>
                                                    {job.company}
                                                </p>

                                                <span className="job-match-job-url">
                                                    {job.url}
                                                </span>

                                            </div>

                                        </div>


                                        <div
                                            className={
                                                `job-match-score ${status.className}`
                                            }
                                        >

                                            {job.overall_score !==
                                                null &&
                                                job.overall_score !==
                                                undefined && (

                                                <strong>
                                                    {
                                                        Math.round(
                                                            job.overall_score
                                                        )
                                                    }%
                                                </strong>

                                            )}

                                            <span>
                                                {status.label}
                                            </span>

                                        </div>


                                        <button
                                            type="button"
                                            className="job-match-view-button"
                                            onClick={() =>
                                                handleViewJob(
                                                    job
                                                )
                                            }
                                        >
                                            {isPersian
                                                ? "مشاهده"
                                                : "View"}
                                        </button>

                                    </article>

                                );
                            })}

                        </div>

                    )}

                </section>

            </main>


            <footer className="job-match-footer">
                {t("footer")}
            </footer>

        </div>
    );
}


export default JobMatch;