from enum import StrEnum


class JobRole(StrEnum):

    BACKEND_DEVELOPER = "backend_developer"

    FRONTEND_DEVELOPER = "frontend_developer"

    FULLSTACK_DEVELOPER = "fullstack_developer"

    DATA_SCIENTIST = "data_scientist"

    MACHINE_LEARNING_ENGINEER = "machine_learning_engineer"

    DEVOPS_ENGINEER = "devops_engineer"

    MOBILE_DEVELOPER = "mobile_developer"

    UI_UX_DESIGNER = "ui_ux_designer"

    QA_ENGINEER = "qa_engineer"

    CYBERSECURITY = "cybersecurity"







'''
ROLE_SKILLS = {
    "backend_developer": [
        "python",
        "fastapi",
        "django",
        "flask",
        "sqlalchemy",
        "postgresql",
        "mysql",
        "sqlite",
        "redis",
        "celery",
        "docker",
        "git",
        "rest api",
        "jwt",
        "linux",
        "nginx",
    ],

    "frontend_developer": [
        "html",
        "css",
        "javascript",
        "typescript",
        "react",
        "next.js",
        "vue",
        "angular",
        "tailwind",
        "redux",
        "git",
    ],

    "fullstack_developer": [
        "python",
        "fastapi",
        "django",
        "javascript",
        "typescript",
        "react",
        "next.js",
        "postgresql",
        "docker",
        "redis",
        "git",
    ],

    "data_scientist": [
        "python",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "scikit-learn",
        "tensorflow",
        "pytorch",
        "sql",
        "statistics",
        "machine learning",
    ],

    "mobile_developer": [
        "flutter",
        "dart",
        "kotlin",
        "java",
        "swift",
        "android",
        "ios",
        "firebase",
        "git",
    ],

    "devops_engineer": [
        "docker",
        "kubernetes",
        "jenkins",
        "terraform",
        "ansible",
        "linux",
        "aws",
        "azure",
        "gcp",
        "nginx",
        "redis",
    ],
}
def get_role_skills(role: str) -> list[str]:
    return ROLE_SKILLS.get(role.lower(), [])
'''