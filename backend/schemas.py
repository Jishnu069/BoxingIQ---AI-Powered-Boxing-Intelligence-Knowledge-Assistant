from pydantic import BaseModel, Field
from typing import List


class QuestionRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        description="Question about the USA Boxing Rulebook"
    )


class SourceReference(BaseModel):

    page: int
    source: str
    distance: float


class QuestionResponse(BaseModel):

    question: str
    answer: str
    sources: List[SourceReference]


class HealthResponse(BaseModel):

    status: str
    message: str