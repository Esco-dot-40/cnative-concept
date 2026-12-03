"""Admin authentication endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/login")
async def login():
    """Admin login with password and TOTP."""
    # TODO: Implement in task 4
    return {"error": "Not implemented yet"}, 501


@router.post("/logout")
async def logout():
    """Admin logout."""
    # TODO: Implement in task 4
    return {"message": "Logged out"}


@router.get("/me")
async def get_current_user():
    """Get current admin user."""
    # TODO: Implement in task 4
    return {"error": "Not authenticated"}, 401
