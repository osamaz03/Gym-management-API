from pydantic import BaseModel , EmailStr , Field , ConfigDict
from typing import Optional


class CreateMember(BaseModel):
    name : str = Field(min_length=2)
    email : EmailStr
    phone : str = Field(min_length=10 , max_length=15)
    age :int = Field(ge=16 , le=100)

class UpdateMember(BaseModel):
    name : Optional[str] = None
    email : Optional[EmailStr] = None
    phone : Optional[str] = None
    age : Optional[str]

class MemberRespone(BaseModel):
    id : int
    name : str
    email : EmailStr
    phone : str
    age : int

    model_config = ConfigDict(from_attributes=True) # to let pydantic to read objects
        

class CreateTrainer(BaseModel):
    name : str = Field(min_length=2)
    specialization : str
    experience_years : int

class UpdateTrainer(BaseModel):
    name : str = None
    specialization : str = None
    exprience_years : int = None

class TrainerRespone(BaseModel):
    id : int
    name : str
    specialization : str 
    exprience_years : int 

    model_config = ConfigDict(from_attributes=True) # to let pydantic to read objects

class CreateGymClass(BaseModel):
    title : str = Field(min_length=3)
    capacity : int = Field(gt=0)
    trainer_id : int

class UpdateGymClass(BaseModel):
    title : str = None
    capacity : int = None
    trainer_id : int = None

class GymClassRespone(BaseModel):
    id : int
    title : str
    capacity : int
    trainer_id : int

    model_config = ConfigDict(from_attributes=True) # to let pydantic to read objects

class CreateEnrollment(BaseModel):
    member_id : int
    gym_classes_id : int

class EnrollmentRespone(BaseModel):
    member_id : int
    gym_classes_id : int



