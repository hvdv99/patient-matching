from sqlalchemy import Column, String, Integer, Date

from db import Base


class TherapistDAO(Base):
    __tablename__ = 'Therapist'
    therapist_id = Column(Integer, primary_key=True)
    name = Column(String)
    practice_since = Column(Date)
    sex = Column(String)
    date_of_birth = Column(Date)
    address = Column(String)
    nr_available_spots = Column(Integer)

    def __init__(self, therapist_id, name, practice_since, sex, date_of_birth, address, nr_available_spots):
        self.therapist_id = therapist_id
        self.name = name
        self.practice_since = practice_since
        self.sex = sex
        self.date_of_birth = date_of_birth
        self.address = address
        self.nr_available_spots = nr_available_spots
