from sqlalchemy.orm import Session
from app.models.note import Note
from app.schemas.note import NoteCreate, NoteUpdate


def create_note(db: Session, note_data: NoteCreate):
    note = Note(**note_data.model_dump())
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def get_all_notes(db: Session, page: int = 1, size: int = 10, title: str | None = None):
    query = db.query(Note)

    # 🔍 Filtering
    if title:
        query = query.filter(Note.title.ilike(f"%{title}%"))

    # 📄 Pagination
    offset = (page - 1) * size

    notes = query.offset(offset).limit(size).all()

    return notes


def get_note_by_id(db: Session, note_id: int) -> Note | None:
    return db.query(Note).filter(Note.id == note_id).first()


def update_note(db: Session, note_id: int, note_data: NoteUpdate) -> Note | None:
    note = get_note_by_id(db, note_id)
    if not note:
        return None

    update_data = note_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(note, key, value)

    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note_id: int) -> bool:
    note = get_note_by_id(db, note_id)
    if not note:
        return False

    db.delete(note)
    db.commit()
    return True
