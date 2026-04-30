from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: str
    password: str
    phone: str


class ReadUsers(BaseModel):
    email: str
    password: str
    phone: str
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=15)

    class Config:
        from_attributes = True

