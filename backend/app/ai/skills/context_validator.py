from app.core.roles import JobRole


class SkillContextValidator:
    """
    Filters extracted skills based on the target job role.

    If a role has no configured category restrictions,
    all extracted skills are accepted.
    """

    ROLE_ALLOWED_CATEGORIES = {
        JobRole.BACKEND_DEVELOPER.value: [
            "Software Development",
            "Database",
            "Cloud",
            "DevOps",
        ],
        JobRole.FRONTEND_DEVELOPER.value: [
            "Frontend",
            "Web",
            "UI",
            "Software Development",
        ],
        JobRole.FULLSTACK_DEVELOPER.value: [
            "Software Development",
            "Frontend",
            "Backend",
            "Database",
            "Cloud",
            "DevOps",
        ],
        JobRole.DATA_SCIENTIST.value: [
            "Data Science",
            "Machine Learning",
            "AI",
            "Database",
        ],
        JobRole.MACHINE_LEARNING_ENGINEER.value: [
            "Machine Learning",
            "AI",
            "Data Science",
            "Cloud",
        ],
        JobRole.DEVOPS_ENGINEER.value: [
            "DevOps",
            "Cloud",
            "Infrastructure",
            "Software Development",
        ],
        JobRole.MOBILE_DEVELOPER.value: [
            "Mobile",
            "Software Development",
        ],
        JobRole.UI_UX_DESIGNER.value: [
            "UI/UX",
            "Design",
        ],
        JobRole.QA_ENGINEER.value: [
            "QA",
            "Testing",
            "Software Development",
        ],
        JobRole.CYBERSECURITY.value: [
            "Cybersecurity",
            "Security",
            "Networking",
        ],
    }

    @classmethod
    def validate(
        cls,
        skill: dict,
        role: str,
    ) -> bool:

        allowed_categories = cls.ROLE_ALLOWED_CATEGORIES.get(role)

        if not allowed_categories:
            return True

        category = skill.get("category")

        return category in allowed_categories