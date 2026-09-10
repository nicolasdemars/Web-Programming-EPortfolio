from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, UUID4, field_validator, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class StructuredDate(StrictModel):
    year: Annotated[int, Field(ge=1, le=9999)]
    month: Annotated[int | None, Field(ge=1, le=12)] = None


class ProfessionalExperience(StrictModel):
    id: UUID4
    kind: Literal["structured"]
    role: Annotated[str, Field(min_length=1)]
    organization: Annotated[str | None, Field(min_length=1)] = None
    location: Annotated[str | None, Field(min_length=1)] = None
    start: StructuredDate | None = None
    end: StructuredDate | None = None
    highlights: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)

    @field_validator("highlights")
    @classmethod
    def reject_duplicate_highlights(cls, highlights: list[str]) -> list[str]:
        if len(highlights) != len(set(highlights)):
            raise ValueError("highlights must remain an ordered, unique list")
        return highlights

    @model_validator(mode="after")
    def reject_certainly_reversed_dates(self):
        if self.start and self.end and self.end.year < self.start.year:
            raise ValueError("end must not precede start")
        if (
            self.start
            and self.end
            and self.end.year == self.start.year
            and self.start.month is not None
            and self.end.month is not None
            and self.end.month < self.start.month
        ):
            raise ValueError("end must not precede start")
        return self


class ExperienceEnvelope(StrictModel):
    schema_version: Literal[2]
    entries: list[ProfessionalExperience]

    @field_validator("entries")
    @classmethod
    def reject_duplicate_ids(
        cls, entries: list[ProfessionalExperience]
    ) -> list[ProfessionalExperience]:
        if len(entries) > 1:
            raise ValueError("this release supports one Professional Experience")
        ids = [entry.id for entry in entries]
        if len(ids) != len(set(ids)):
            raise ValueError("entry ids must be unique within the CV")
        return entries


class CVDraft(StrictModel):
    nom: Annotated[str, Field(min_length=1)]
    prenom: Annotated[str, Field(min_length=1)]
    email: Annotated[str, Field(min_length=1)]
    telephone: Annotated[str, Field(min_length=1)]
    titre: Annotated[str, Field(min_length=1)]
    resume: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)
    experiences: ExperienceEnvelope
    formations: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)
    competences: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)
    langues: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)

    @field_validator("experiences")
    @classmethod
    def require_one_experience(cls, experiences: ExperienceEnvelope) -> ExperienceEnvelope:
        if len(experiences.entries) != 1:
            raise ValueError("exactly one Professional Experience is required")
        return experiences
