"""Public API endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/home")
async def get_home():
    """Get homepage content."""
    return {
        "identity": {
            "name": "ClassicNative",
            "tagline": "Content Creator & Streamer"
        },
        "live_status": None,
        "featured_wins": [],
        "recent_highlights": [],
        "announcement": None
    }


@router.get("/about")
async def get_about():
    """Get about page content."""
    return {
        "content": "Welcome to ClassicNative. Content coming soon."
    }


@router.get("/wins")
async def get_wins():
    """Get published wins."""
    return {
        "featured": [],
        "categories": [],
        "wins": []
    }


@router.get("/videos")
async def get_videos():
    """Get published videos."""
    return {
        "featured": [],
        "categories": [],
        "videos": []
    }


@router.get("/links")
async def get_links():
    """Get social and community links."""
    return {
        "social": [],
        "community": [],
        "contact": []
    }


@router.get("/live")
async def get_live_status():
    """Get current Kick stream status."""
    # TODO: Implement Kick API integration
    return {
        "is_live": False,
        "title": None,
        "viewer_count": None,
        "url": f"https://kick.com/classicnative"
    }
