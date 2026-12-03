from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models import ApprovalStatus


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class NicheCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    summary: str | None = None
    score: float = Field(default=0, ge=0, le=100)


class NicheOut(ORMModel):
    id: int
    name: str
    summary: str | None
    score: float
    created_at: datetime


class ScriptCreate(BaseModel):
    niche_id: int | None = None
    topic: str = Field(min_length=2, max_length=240)
    title: str | None = Field(default=None, max_length=240)
    caption: str | None = None
    body: str = Field(min_length=1)


class ScriptOut(ORMModel):
    id: int
    niche_id: int | None
    topic: str
    title: str | None
    caption: str | None
    body: str
    status: ApprovalStatus
    created_at: datetime


class StatusUpdate(BaseModel):
    status: ApprovalStatus


class ScheduleCreate(BaseModel):
    script_id: int
    platform: str = Field(min_length=2, max_length=30)
    publish_at: datetime


class ScheduleOut(ORMModel):
    id: int
    script_id: int
    platform: str
    publish_at: datetime
    status: ApprovalStatus
    external_post_id: str | None
    published: bool
    created_at: datetime


class ReplyDraftCreate(BaseModel):
    platform: str = Field(min_length=2, max_length=30)
    source_post_id: str | None = None
    incoming_text: str = Field(min_length=1)
    draft_text: str = Field(min_length=1)


class ReplyDraftOut(ORMModel):
    id: int
    platform: str
    source_post_id: str | None
    incoming_text: str
    draft_text: str
    status: ApprovalStatus
    created_at: datetime
