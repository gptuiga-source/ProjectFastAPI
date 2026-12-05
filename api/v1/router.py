from .book import router as router_book
from fastapi import APIRouter


router = APIRouter(prefix="/api/v1")


router.include_router(router_book)