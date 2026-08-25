from app.models.job_role import JobRole

from app.repositories.base_repository import (
    BaseRepository,
)


class RoleRepository(
    BaseRepository[JobRole]
):

    model = JobRole

    def get_by_name(
        self,
        role_name: str,
    ):

        return (
            self.query()
            .filter(
                JobRole.name == role_name
            )
            .first()
        )

    def get_role_skills(
        self,
        role_name: str,
    ) -> list[str]:

        role = self.get_by_name(
            role_name,
        )

        if role is None:
            return []

        return [
            item.skill.name
            for item in role.skills
        ]