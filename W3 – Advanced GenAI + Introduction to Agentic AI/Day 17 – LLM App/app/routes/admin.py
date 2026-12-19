
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User

from app.schemas import UserResponse

from app.dependencies import require_admin


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get(
    "/users",
    response_model=list[UserResponse]
)
def get_all_users(

    admin: User = Depends(require_admin),

    db: Session = Depends(get_db)

):

    users = db.query(User).all()

    return users
