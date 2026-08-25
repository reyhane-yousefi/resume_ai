import { useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation } from "react-i18next";
import "./Resume.css";

import {
    uploadResume,
    getMyResumes,
    deleteResume,
} from "../api.js";


function Resume() {
    const { t, i18n } = useTranslation();

    const isPersian = i18n.language === "fa";

    const navigate = useNavigate();

    const [selectedFile, setSelectedFile] = useState(null);

    const [isDragging, setIsDragging] = useState(false);

    const [resumes, setResumes] = useState([]);

    const [resumesLoading, setResumesLoading] =
        useState(true);

    const [showResumes, setShowResumes] =
        useState(false);

    const [isUploading, setIsUploading] =
        useState(false);

    const [uploadError, setUploadError] =
        useState("");

    const [uploadedResumeId, setUploadedResumeId] =
        useState(null);

    const fileInputRef = useRef(null);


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


    useEffect(() => {
        const loadResumes = async () => {

            try {

                setResumesLoading(true);

                const data =
                    await getMyResumes();

                setResumes(
                    Array.isArray(data)
                        ? data
                        : []
                );

            } catch (error) {

                console.error(
                    "Failed to load resumes:",
                    error
                );

            } finally {

                setResumesLoading(false);

            }
        };


        loadResumes();

    }, []);


    const changeLanguage = (language) => {

        i18n.changeLanguage(language);

        localStorage.setItem(
            "language",
            language
        );
    };

    const handleDeleteResume = async (
        event,
        resumeId
    ) => {
        event.stopPropagation();

        const confirmed = window.confirm(
            isPersian
                ? "آیا مطمئن هستید که می‌خواهید این رزومه را حذف کنید؟"
                : "Are you sure you want to delete this resume?"
        );

        if (!confirmed) {
            return;
        }

        try {
            await deleteResume(resumeId);

            const normalizedId = String(resumeId);

            setResumes((currentResumes) =>
                currentResumes.filter(
                    (resume) =>
                        String(resume.id) !== normalizedId
                )
            );

            const selectedResumeId =
                localStorage.getItem(
                    "selected_resume_id"
                );

            const latestResumeId =
                localStorage.getItem(
                    "latest_resume_id"
                );

            if (
                selectedResumeId === normalizedId
            ) {
                localStorage.removeItem(
                    "selected_resume_id"
                );
            }

            if (
                latestResumeId === normalizedId
            ) {
                localStorage.removeItem(
                    "latest_resume_id"
                );
            }

            if (
                String(uploadedResumeId) ===
                normalizedId
            ) {
                setUploadedResumeId(null);
            }

        } catch (error) {
            console.error(
                "Failed to delete resume:",
                error
            );

            alert(
                error?.response?.data?.detail ||
                (
                    isPersian
                        ? "حذف رزومه انجام نشد."
                        : "Failed to delete resume."
                )
            );
        }
    };


    const handleResumeSelect = (resumeId) => {

        const normalizedId =
            String(resumeId);


        localStorage.setItem(
            "selected_resume_id",
            normalizedId
        );


        localStorage.setItem(
            "latest_resume_id",
            normalizedId
        );


        navigate("/resume-analysis");
    };


    const isValidFile = (file) => {

        if (!file) {
            return false;
        }


        const allowedTypes = [
            "application/pdf",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ];


        const allowedExtensions = [
            ".pdf",
            ".docx",
        ];


        const fileName =
            file.name.toLowerCase();


        return (
            allowedTypes.includes(
                file.type
            ) ||
            allowedExtensions.some(
                (extension) =>
                    fileName.endsWith(
                        extension
                    )
            )
        );
    };


    const handleFileSelect = (file) => {

        if (!file) {
            return;
        }


        if (!isValidFile(file)) {

            alert(
                isPersian
                    ? "لطفاً فقط فایل PDF یا DOCX انتخاب کنید."
                    : "Please select a PDF or DOCX file."
            );

            return;
        }


        setSelectedFile(file);

        setUploadedResumeId(null);

        setUploadError("");
    };


    const handleInputChange = (event) => {

        const file =
            event.target.files?.[0];

        handleFileSelect(file);
    };


    const handleDrop = (event) => {

        event.preventDefault();
        event.stopPropagation();

        setIsDragging(false);


        const resumeId =
            event.dataTransfer.getData(
                "application/x-resume-id"
            );


        if (resumeId) {

            handleResumeSelect(
                resumeId
            );

            return;
        }


        const file =
            event.dataTransfer.files?.[0];


        handleFileSelect(file);
    };


    const handleDragOver = (event) => {

        event.preventDefault();
        event.stopPropagation();

        event.dataTransfer.dropEffect =
            "copy";

        setIsDragging(true);
    };


    const handleDragLeave = (event) => {

        event.preventDefault();

        setIsDragging(false);
    };


    const openFilePicker = () => {

        fileInputRef.current?.click();
    };


    const removeFile = () => {

        setSelectedFile(null);

        setUploadedResumeId(null);

        setUploadError("");


        if (fileInputRef.current) {

            fileInputRef.current.value =
                "";
        }
    };


    const handleUpload = async () => {

        if (!selectedFile) {
            return;
        }


        setIsUploading(true);

        setUploadError("");

        setUploadedResumeId(null);


        try {

            const resume =
                await uploadResume({
                    file: selectedFile,
                    title: selectedFile.name,
                });


            console.log(
                "Resume uploaded successfully:",
                resume
            );


            if (!resume?.id) {

                throw new Error(
                    isPersian
                        ? "رزومه آپلود شد اما شناسه رزومه دریافت نشد."
                        : "Resume uploaded but no resume ID was returned."
                );
            }


            const resumeId =
                String(resume.id);


            /*
              Important:
              The newly uploaded resume becomes
              the active resume immediately.
             */

            localStorage.setItem(
                "selected_resume_id",
                resumeId
            );


            localStorage.setItem(
                "latest_resume_id",
                resumeId
            );


            setUploadedResumeId(
                resume.id
            );


            setResumes(
                (currentResumes) => {

                    const alreadyExists =
                        currentResumes.some(
                            (item) =>
                                String(item.id) ===
                                resumeId
                        );


                    if (alreadyExists) {
                        return currentResumes;
                    }


                    return [
                        ...currentResumes,
                        resume,
                    ];
                }
            );


            /*
            Keep the selected file visible.
            The user can now explicitly go to
            Resume Analysis.
             */

            alert(
                isPersian
                    ? "رزومه با موفقیت آپلود شد."
                    : "Resume uploaded successfully."
            );

        } catch (error) {

            console.error(
                "Resume upload error:",
                error
            );


            setUploadError(
                error?.response?.data?.detail ||
                error?.message ||
                (
                    isPersian
                        ? "آپلود رزومه انجام نشد."
                        : "Resume upload failed."
                )
            );

        } finally {

            setIsUploading(false);
        }
    };


    const goToUploadedJobMatch = () => {

        if (!uploadedResumeId) {
            return;
        }


        const resumeId =
            String(uploadedResumeId);


        localStorage.setItem(
            "selected_resume_id",
            resumeId
        );


        localStorage.setItem(
            "latest_resume_id",
            resumeId
        );

        navigate("/job-match");

    };


    return (
        <div className="resume-page">

            <header className="resume-header">

                <Link
                    to="/"
                    className="resume-logo"
                >
                    {t("appName")}
                </Link>


                <div className="resume-header-actions">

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
                        className="resume-dashboard-link"
                    >
                        {isPersian
                            ? "فضای کاری من"
                            : "My Workspace"}
                    </Link>

                </div>

            </header>


            <div
                className="resume-library"
                dir="ltr"
            >

                <button
                    type="button"
                    className="resume-library-trigger"
                    onClick={() =>
                        setShowResumes(
                            (current) =>
                                !current
                        )
                    }
                >
                    {isPersian
                        ? "رزومه‌های من"
                        : "My Resumes"}
                </button>


                {showResumes && (

                    <div
                        className="resume-library-panel"
                        dir="ltr"
                    >

                        {resumesLoading ? (

                            <div className="resume-library-message">
                                {isPersian
                                    ? "در حال دریافت رزومه‌ها..."
                                    : "Loading resumes..."}
                            </div>

                        ) : resumes.length === 0 ? (

                            <div className="resume-library-message">
                                {isPersian
                                    ? "هنوز رزومه‌ای ندارید."
                                    : "No resumes found."}
                            </div>

                        ) : (

                            <div className="resume-library-list">

                                {resumes.map(
                                    (resume, index) => (

                                        <div
                                            key={resume.id}
                                            className="resume-library-item"
                                            draggable
                                            onDragStart={(
                                                event
                                            ) => {

                                                event.dataTransfer.setData(
                                                    "application/x-resume-id",
                                                    String(
                                                        resume.id
                                                    )
                                                );

                                                event.dataTransfer.effectAllowed =
                                                    "copy";
                                            }}
                                            onClick={() =>
                                                handleResumeSelect(
                                                    resume.id
                                                )
                                            }
                                        >

                                            <span className="resume-library-number">
                                                {index + 1}.
                                            </span>


                                            <span className="resume-library-title">
                                                {resume.title}
                                            </span>


                                            {resume.summary && (

                                                <span className="resume-library-summary">
                                                    {
                                                        resume.summary
                                                    }
                                                </span>

                                            )}

                                            <button
                                                type="button"
                                                className="resume-delete-button"
                                                onClick={(event) =>
                                                    handleDeleteResume(
                                                        event,
                                                        resume.id
                                                    )
                                                }
                                                title={
                                                    isPersian
                                                        ? "حذف رزومه"
                                                        : "Delete resume"
                                                }
                                            >
                                                🗑️
                                            </button>

                                        </div>

                                    )
                                )}

                            </div>

                        )}

                    </div>

                )}

            </div>


            <main className="resume-main">

                <section className="resume-intro">

                    <h1>
                        {isPersian
                            ? "رزومه خود را اضافه کنید"
                            : "Add your resume"}
                    </h1>


                    <p>
                        {isPersian
                            ? "رزومه خود را آپلود کنید تا بتوانیم آن را برای تحلیل آماده کنیم."
                            : "Upload your resume so we can prepare it for analysis."}
                    </p>

                </section>


                <section className="resume-upload-section">

                    {!selectedFile && (

                        <div
                            className={
                                isDragging
                                    ? "resume-dropzone dragging"
                                    : "resume-dropzone"
                            }
                            onClick={
                                openFilePicker
                            }
                            onDragEnter={
                                handleDragOver
                            }
                            onDragOver={
                                handleDragOver
                            }
                            onDragLeave={
                                handleDragLeave
                            }
                            onDrop={
                                handleDrop
                            }
                            tabIndex={0}
                            onKeyDown={(
                                event
                            ) => {

                                if (
                                    event.key ===
                                        "Enter" ||
                                    event.key ===
                                        " "
                                ) {

                                    event.preventDefault();

                                    openFilePicker();
                                }
                            }}
                        >

                            <div className="resume-upload-icon">
                                ↑
                            </div>


                            <h2>
                                {isPersian
                                    ? "رزومه خود را اینجا بکشید"
                                    : "Drag and drop your resume here"}
                            </h2>


                            <p>
                                {isPersian
                                    ? "یا برای انتخاب فایل کلیک کنید"
                                    : "or click to choose a file"}
                            </p>


                            <span className="resume-file-types">
                                PDF or DOCX
                            </span>

                        </div>

                    )}


                    {selectedFile && (

                        <div className="resume-file-card">

                            <div className="resume-file-icon">
                                📄
                            </div>


                            <div className="resume-file-info">

                                <h2>
                                    {selectedFile.name}
                                </h2>


                                <p>
                                    {(
                                        selectedFile.size /
                                        1024 /
                                        1024
                                    ).toFixed(2)}{" "}
                                    MB
                                </p>

                            </div>


                            <button
                                type="button"
                                className="resume-remove-button"
                                onClick={
                                    removeFile
                                }
                                disabled={
                                    isUploading
                                }
                            >
                                {isPersian
                                    ? "حذف"
                                    : "Remove"}
                            </button>


                            {!uploadedResumeId && (

                                <button
                                    type="button"
                                    className="resume-upload-button"
                                    onClick={
                                        handleUpload
                                    }
                                    disabled={
                                        isUploading
                                    }
                                >
                                    {isUploading
                                        ? (
                                            isPersian
                                                ? "در حال آپلود..."
                                                : "Uploading..."
                                        )
                                        : (
                                            isPersian
                                                ? "آپلود رزومه"
                                                : "Upload Resume"
                                        )}
                                </button>

                            )}


                            {uploadedResumeId && (

                                <button
                                    type="button"
                                    className="resume-upload-button"
                                    onClick={
                                        goToUploadedJobMatch
                                    }
                                >
                                    {isPersian
                                        ? "رفتن به Job Match"
                                        : "Go to Job Match"}
                                </button>

                            )}

                        </div>

                    )}


                    {uploadError && (

                        <div
                            className="resume-upload-error"
                            role="alert"
                        >
                            {uploadError}
                        </div>

                    )}


                    <input
                        ref={fileInputRef}
                        type="file"
                        accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                        onChange={
                            handleInputChange
                        }
                        className="resume-file-input"
                    />

                </section>


                <section className="resume-info-grid">

                    <div className="resume-info-card">

                        <div className="resume-info-icon">
                            📄
                        </div>


                        <h3>
                            {isPersian
                                ? "فرمت‌های قابل قبول"
                                : "Supported formats"}
                        </h3>


                        <p>
                            {isPersian
                                ? "فایل‌های PDF و DOCX قابل قبول هستند."
                                : "PDF and DOCX files are supported."}
                        </p>

                    </div>


                    <div className="resume-info-card">

                        <div className="resume-info-icon">
                            🔒
                        </div>


                        <h3>
                            {isPersian
                                ? "امن و خصوصی"
                                : "Private and secure"}
                        </h3>


                        <p>
                            {isPersian
                                ? "رزومه شما برای تحلیل شخصی شما استفاده خواهد شد."
                                : "Your resume will be used for your personal analysis."}
                        </p>

                    </div>


                    <div className="resume-info-card">

                        <div className="resume-info-icon">
                            ✨
                        </div>


                        <h3>
                            {isPersian
                                ? "آماده تحلیل"
                                : "Ready for analysis"}
                        </h3>


                        <p>
                            {isPersian
                                ? "بعد از آپلود، رزومه برای مرحله تحلیل آماده می‌شود."
                                : "After upload, your resume will be ready for analysis."}
                        </p>

                    </div>

                </section>

            </main>


            <footer className="resume-footer">
                {t("footer")}
            </footer>

        </div>
    );
}


export default Resume;