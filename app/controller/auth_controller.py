from fastapi import HTTPException, APIRouter, status, Depends
from fastapi import security
from sqlalchemy.ext.asyncio import AsyncSession
from app.constants.response_messages import ResponseMessages
from app.schema.auth_schema import *

from app.config.database import get_db
from app.services.auth_services import AuthService
from app.middlewares.auth_middleware import get_current_user
from app.utils.utils import create_jwt
from fastapi.security import HTTPBearer
from app.dependencies.handler_response import create_response



router = APIRouter()

security = HTTPBearer()


@router.post('/login')
async def login(payload:AuthSchema, db: AsyncSession = Depends(get_db)):
    service = AuthService(db)
    user = await service.auth_service(payload.username, payload.password)    
    return user
    

@router.post('/register', response_model=RegisterOut)
async def register(payload:RegisterSchema, db: AsyncSession = Depends(get_db)):
    service = AuthService(db)
    result =  await service.register_auth(payload)
    return result

@router.get('/me')
def me(current_user = Depends(get_current_user)):
    return current_user