import axios from "axios";

const API_BASE_URL =
    import.meta.env.VITE_API_BASE_URL ||
    "http://127.0.0.1:8000";

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        "Content-Type": "application/json",
    },
});

api.interceptors.request.use(
    (config) => {
        const token =
            localStorage.getItem("access_token");

        if (token) {
            config.headers =
                config.headers || {};

            config.headers.Authorization =
                `Bearer ${token}`;
        }

        return config;
    },
    (error) => {
        return Promise.reject(error);
    }
);

export async function loginUser({
    email,
    password,
}) {
    const response = await api.post(
        "/auth/login",
        {
            email,
            password,
        }
    );

    return response.data;
}

export async function registerUser({
    email,
    password,
}) {
    const response = await api.post(
        "/auth/register",
        {
            email,
            password,
        }
    );

    return response.data;
}

export async function getCurrentUser() {
    const response = await api.get("/auth/me");
    return response.data;
}

export async function uploadResume({
    file,
    title,
    summary = "",
    jobRoleId = null,
}) {
    const formData = new FormData();

    formData.append("file", file);
    formData.append("title", title);

    if (summary) {
        formData.append(
            "summary",
            summary
        );
    }

    if (jobRoleId !== null) {
        formData.append(
            "job_role_id",
            String(jobRoleId)
        );
    }

    const response = await api.post(
        "/resumes/upload",
        formData,
        {
            headers: {
                "Content-Type":
                    "multipart/form-data",
            },
        }
    );

    return response.data;
}

export async function getMyResumes() {
    const response = await api.get("/resumes");

    return response.data;
}

export async function getResumeAnalysis(
    resumeId
) {
    const response = await api.get(
        `/resumes/${resumeId}/analysis`
    );

    return response.data;
}

export async function getAnalysisStatus(
    resumeId
) {
    const response = await api.get(
        `/resumes/${resumeId}/analysis/status`
    );

    return response.data;
}

export async function retryResumeAnalysis(
    resumeId
) {
    const response = await api.post(
        `/resumes/${resumeId}/retry-analysis`
    );

    return response.data;
}

export async function deleteResume(resumeId) {
    const response = await api.delete(
        `/resumes/${resumeId}`
    );

    return response.data;
}

export async function createJob({
    url,
}) {
    const response = await api.post(
        "/jobs",
        {
            url,
        }
    );

    return response.data;
}


export async function matchResumeWithJob(
    resumeId,
    jobUrl
) {
    const response = await api.post(
        `/jobs/match/${resumeId}`,
        {
            job_url: jobUrl,
        }
    );

    return response.data;
}

export async function getJobMatch(jobMatchId) {
    const response = await api.get(
        `/jobs/match/${jobMatchId}`
    );

    return response.data;
}

export default api;


