from typing import Annotated, Dict

from fastapi import APIRouter, HTTPException, status, Depends

from ..dto import UserDto, UserCreateDto
from ..deps import services, auth
from ..service import UserService
from ..model import UserStatus, Admin


router = APIRouter(prefix="/users", tags=["Users Router"])


@router.post(
    path="/create",
    summary="Create User",
    description="Create new User. Available for authenticated administrators",
)
async def create_user(
    dto: UserCreateDto,
    _: Annotated[Admin, Depends(auth.get_current_user)],
    user_service: Annotated[UserService, Depends(services.get_user_service)],
) -> UserDto:
    try:
        return await user_service.create_user(dto=dto)
    except KeyError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    path="/get/{email}",
    summary="Get User",
    description="Get User by email. Available for authenticated administrators",
)
async def get_user_by_email(
    email: str,
    _: Annotated[Admin, Depends(auth.get_current_user)],
    user_service: Annotated[UserService, Depends(services.get_user_service)],
) -> UserDto:
    try:
        return await user_service.get_user_by_email(email=email)
    except KeyError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete(
    path="/delete/{email}",
    summary="Delete User",
    description="Delete User by email. Available for authenticated administrators",
)
async def delete_user_by_email(
    email: str,
    _: Annotated[Admin, Depends(auth.get_current_user)],
    user_service: Annotated[UserService, Depends(services.get_user_service)],
) -> Dict[str, str]:
    try:
        return await user_service.delete_user_by_email(email=email)
    except KeyError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    path="/list",
    summary="Get Users",
    description="Get list Users. Available for authenticated administrators",
    response_model=list[UserDto],
)
async def get_list_users(
    _: Annotated[Admin, Depends(auth.get_current_user)],
    user_service: Annotated[UserService, Depends(services.get_user_service)],
) -> list[UserDto]:
    try:
        return await user_service.get_list_users()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.patch(
    path="/update",
    summary="Update User",
    description="Update User status. Available for authenticated administrators",
)
async def update_status_user(
    status_user: UserStatus,
    email: str,
    _: Annotated[Admin, Depends(auth.get_current_user)],
    user_service: Annotated[UserService, Depends(services.get_user_service)],
) -> UserDto:
    try:
        return await user_service.update_status_user(status=status_user, email=email)
    except KeyError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
