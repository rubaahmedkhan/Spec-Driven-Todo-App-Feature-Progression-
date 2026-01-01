"""
Authentication routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from datetime import datetime, timedelta
from app.db.database import get_session
from app.models.user import User
from app.schemas.auth import SignupInput, LoginInput, AuthSession, UserResponse
from app.core.security import get_password_hash, verify_password, create_access_token
from app.core.config import settings


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=AuthSession, status_code=status.HTTP_201_CREATED)
async def signup(
    signup_data: SignupInput,
    session: AsyncSession = Depends(get_session)
):
    """
    Create a new user account and return authentication session.
    """
    # Check if user already exists
    statement = select(User).where(User.email == signup_data.email)
    result = await session.execute(statement)
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(signup_data.password)
    new_user = User(
        email=signup_data.email,
        hashed_password=hashed_password
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    # Create JWT token
    token_data = {"user_id": new_user.id, "email": new_user.email}
    token = create_access_token(token_data)
    expires_at = datetime.utcnow() + timedelta(days=settings.JWT_EXPIRATION_DAYS)

    # Return session
    return AuthSession(
        user=UserResponse(id=new_user.id, email=new_user.email),
        token=token,
        expiresAt=expires_at
    )


@router.post("/login", response_model=AuthSession)
async def login(
    login_data: LoginInput,
    session: AsyncSession = Depends(get_session)
):
    """
    Login with email and password, return authentication session.
    """
    # Find user by email
    statement = select(User).where(User.email == login_data.email)
    result = await session.execute(statement)
    user = result.scalar_one_or_none()

    # Verify credentials
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create JWT token
    token_data = {"user_id": user.id, "email": user.email}
    token = create_access_token(token_data)
    expires_at = datetime.utcnow() + timedelta(days=settings.JWT_EXPIRATION_DAYS)

    # Return session
    return AuthSession(
        user=UserResponse(id=user.id, email=user.email),
        token=token,
        expiresAt=expires_at
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout():
    """
    Logout (client-side token removal, no server-side action needed for JWT).
    """
    # With JWT, logout is handled client-side by removing the token
    # No server-side action needed for stateless JWT
    return None
