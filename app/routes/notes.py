from fastapi import APIRouter, HTTPException, Query, status, Depends
from app.schemas.note import NoteCreate, NoteUpdate, NoteResponse
from app.services.note_service import (
    create_note,
    get_all_notes,
    get_note_by_id,
    update_note,
    delete_note,
)
from sqlalchemy.orm import Session
from app.db.deps import get_db
from typing import List
from app.core.deps import get_current_user

router = APIRouter(prefix="/notes", tags=["Notes"])


@router.post("", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create_note_route(note_data: NoteCreate, db: Session = Depends(get_db)):
    return create_note(db, note_data)


@router.get("", response_model=List[NoteResponse])
def get_notes_route(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    title: str | None = None,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return get_all_notes(db, page, size, title)


@router.get("/{note_id}", response_model=NoteResponse)
def get_note_route_by_id(note_id: int, db: Session = Depends(get_db)):
    note = get_note_by_id(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.put("/{note_id}", response_model=NoteResponse)
def update_note_route(
    note_id: int, note_data: NoteUpdate, db: Session = Depends(get_db)
):
    note = update_note(db, note_id, note_data)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note_route(note_id: int, db: Session = Depends(get_db)):
    deleted = delete_note(db, note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    return None
