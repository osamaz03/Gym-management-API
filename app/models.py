from sqlalchemy import Column , Integer , ForeignKey , Table , String
from sqlalchemy.orm import relationship
from app.database.gym_database import BASE

enrolments = Table(
    "enrollments",
    BASE.metadata,
    Column("member_id",ForeignKey("members.id"),primary_key=True),
    Column("gym_classes_id",ForeignKey("gym_classes.id"),primary_key=True)
)


class Members(BASE):
    __tablename__ = "members"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    email = Column(String)
    phone = Column(Integer)
    age = Column(Integer)

    gym_classes = relationship(
        "GymClasses",
        secondary=enrolments,
        back_populates="members"
    )


class Trainers(BASE):
    __tablename__ = "trainers"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    specialization = Column(String)
    experience_years = Column(Integer)

    gym_classes = relationship(
        "GymClasses",
        back_populates="trainer"

    )



class GymClasses(BASE):
    __tablename__ = "gym_classes"
    id = Column(Integer,primary_key=True)
    title = Column(String)
    capacity = Column(Integer)
    trainer_id = Column(Integer,ForeignKey("trainers.id"))


    members = relationship(
        "Members",
        secondary=enrolments,
        back_populates="gym_classes"
    )

    trainer = relationship(
        "Trainers",
        secondary=enrolments,
        back_populates="gym_classes"
    )


