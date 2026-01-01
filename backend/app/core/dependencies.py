"""
FastAPI dependencies for authentication and authorization
"""
from fastapi import Depends, HTTPException, status, Header
from typing import Optional
from app.core.security import decode_access_token
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from app.db.database import get_session
from app.models.user import User


async def get_current_user_id(authorization: Optional[str] = Header(None)) -> str:
    """
    Extract and validate JWT token from Authorization header.
    Returns the user_id from the token.
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication token is missing or invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        # Extract token from "Bearer <token>"
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise ValueError("Invalid authentication scheme")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication token is missing or invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Decode and validate token
    payload = decode_access_token(token)
    user_id: str = payload.get("user_id")

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )

    return user_id


async def verify_user_access(
    user_id_path: str,
    current_user_id: str = Depends(get_current_user_id)
) -> str:
    """
    Verify that the user_id in the URL path matches the authenticated user's ID.
    Returns the verified user_id.
    """
    if user_id_path != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource",
        )
    return current_user_id
