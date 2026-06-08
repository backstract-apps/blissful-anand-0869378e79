from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LegacyUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadLegacyUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralEvents(BaseModel):
    referrer_id: int
    referred_user_id: int
    created_at_dt: Optional[Any]=None


class ReadReferralEvents(BaseModel):
    referrer_id: int
    referred_user_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WaitlistUsers(BaseModel):
    email: str
    referral_code: str
    referred_by_code: Optional[str]=None
    referral_count: int
    queue_position: Optional[Union[int, float]]=None
    confirmed: int
    created_at_dt: Optional[Any]=None


class ReadWaitlistUsers(BaseModel):
    email: str
    referral_code: str
    referred_by_code: Optional[str]=None
    referral_count: int
    queue_position: Optional[Union[int, float]]=None
    confirmed: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWaitlistUsers(BaseModel):
    email: str = Field(..., max_length=255)
    referral_code: str = Field(..., max_length=20)
    referred_by_code: Optional[str]=None
    referral_count: Union[int, float] = Field(...)
    queue_position: Optional[Union[int, float]]=None
    confirmed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    referral_code: str = Field(..., max_length=20)
    referred_by_code: Optional[str]=None
    referral_count: Union[int, float] = Field(...)
    queue_position: Optional[Union[int, float]]=None
    confirmed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLegacyUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLegacyUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferralEvents(BaseModel):
    referrer_id: Union[int, float] = Field(...)
    referred_user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    referrer_id: Union[int, float] = Field(...)
    referred_user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWaitlistUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
