from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Niche, ReplyDraft, Schedule, Script
from app.schemas import (
    NicheCreate,
    ReplyDraftCreate,
    ScheduleCreate,
    ScriptCreate,
    StatusUpdate,
)

router = APIRouter()


@router.get("/niches")
def list_niches(db: Session = Depends(get_db)):
    return db.query(Niche).order_by(Niche.created_at.desc()).all()


@router.post("/niches", status_code=201)
def create_niche(payload: NicheCreate, db: Session = Depends(get_db)):
    if db.query(Niche).filter(Niche.name == payload.name).first():
        raise HTTPException(409, "A niche with that name already exists")
    item = Niche(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("/scripts")
def list_scripts(db: Session = Depends(get_db)):
    return db.query(Script).order_by(Script.created_at.desc()).all()


@router.post("/scripts", status_code=201)
def create_script(payload: ScriptCreate, db: Session = Depends(get_db)):
    item = Script(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/scripts/{script_id}/status")
def set_script_status(script_id: int, payload: StatusUpdate, db: Session = Depends(get_db)):
    item = db.query(Script).filter(Script.id == script_id).first()
    if not item:
        raise HTTPException(404, "Script not found")
    item.status = payload.status
    db.commit()
    db.refresh(item)
    return item


@router.get("/schedules")
def list_schedules(db: Session = Depends(get_db)):
    return db.query(Schedule).order_by(Schedule.publish_at.asc()).all()


@router.post("/schedules", status_code=201)
def create_schedule(payload: ScheduleCreate, db: Session = Depends(get_db)):
    script = db.query(Script).filter(Script.id == payload.script_id).first()
    if not script:
        raise HTTPException(404, "Script not found")
    if script.status.value != "approved":
        raise HTTPException(400, "The script must be approved before scheduling")
    item = Schedule(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/schedules/{schedule_id}/status")
def set_schedule_status(schedule_id: int, payload: StatusUpdate, db: Session = Depends(get_db)):
    item = db.query(Schedule).filter(Schedule.id == schedule_id).first()
    if not item:
        raise HTTPException(404, "Schedule not found")
    item.status = payload.status
    db.commit()
    db.refresh(item)
    return item


@router.get("/reply-drafts")
def list_reply_drafts(status: str | None = Query(default=None), db: Session = Depends(get_db)):
    query = db.query(ReplyDraft)
    if status:
        query = query.filter(ReplyDraft.status == status)
    return query.order_by(ReplyDraft.created_at.desc()).all()


@router.post("/reply-drafts", status_code=201)
def create_reply_draft(payload: ReplyDraftCreate, db: Session = Depends(get_db)):
    item = ReplyDraft(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/reply-drafts/{draft_id}/status")
def set_reply_status(draft_id: int, payload: StatusUpdate, db: Session = Depends(get_db)):
    item = db.query(ReplyDraft).filter(ReplyDraft.id == draft_id).first()
    if not item:
        raise HTTPException(404, "Reply draft not found")
    item.status = payload.status
    db.commit()
    db.refresh(item)
    return item
