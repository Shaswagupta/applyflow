
from uuid import uuid4

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import User


with SessionLocal() as db:
    try:
        user = User(
            email=f"test-{uuid4()}@example.com",
            password_hash="test-only-placeholder"
        )

        db.add(user)
        db.flush()

        result = db.scalar(
            select(User).where(User.id == user.id)
        )

        assert result is not None
        assert result.email == user.email

        print("User insertion: PASSED")
        print("User retrieval: PASSED")

    finally:
        db.rollback()
