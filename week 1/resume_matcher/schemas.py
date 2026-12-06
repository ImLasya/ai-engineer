from pydantic import BaseModel


class Resume(BaseModel):
    skills: list[str]
    experience: list[str]
    projects: list[str]


class HRRequirements(BaseModel):
    skills: list[str]
    experience: list[str]
    projects: list[str]


class MatchResult(BaseModel):
    matched_skills: list[str]
    missing_skills: list[str]

    matched_experience: list[str]
    missing_experience: list[str]

    matched_projects: list[str]
    missing_projects: list[str]

    matching_percentage: float