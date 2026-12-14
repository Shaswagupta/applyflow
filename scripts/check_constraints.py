
from uuid import uuid4

from sqlalchemy.exc import IntegrityError

from app.db.session import SessionLocal
from app.models import User


email = f"test-{uuid4()}@example.com"

with SessionLocal() as db:
    try:
        first_user = User(
            email=email,
            password_hash="test-only-placeholder"
        )

        db.add(first_user)
        db.flush()

        print("First user insertion: PASSED")

        duplicate_user = User(
            email=f" {email.upper()} ",
            password_hash="test-only-placeholder"
        )

        db.add(duplicate_user)

        try:
            db.flush()
        except IntegrityError as error:
            if (
                error.orig.diag.constraint_name
                != "uq_users_email_normalized"
            ):
                raise

            print("Duplicate email rejection: PASSED")
        else:
            raise AssertionError("Duplicate email accepted")

    finally:
        db.rollback()
