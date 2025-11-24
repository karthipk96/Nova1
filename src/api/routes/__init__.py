from fastapi import APIRouter
from .users import router as users_router
from .accounts import router as accounts_router

router = APIRouter(prefix="/api/v1")

@router.get("/health")
def health_check():
    return {"status": "ok"}

router.include_router(users_router)
router.include_router(accounts_router)
