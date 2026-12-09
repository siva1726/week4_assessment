
from pydantic import BaseModel, Field


class ResumeData(BaseModel):
    name: str = Field(
        description="Candidate's full name"
    )

    skills: list[str] = Field(
        min_length=1,
        description="List of technical and professional skills"
    )

    years_experience: int = Field(
        ge=0,
        le=50,
        description="Total years of work experience"
    )
