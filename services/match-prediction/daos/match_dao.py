from sqlalchemy import Column, String, Integer

from db import Base


class PatientDAO(Base):
    __tablename__ = 'Match'
    id = Column(Integer, primary_key=True)  # Auto generated primary key
    match_id = Column(String)
    patient_id = Column(String)
    therapist_id = Column(String)
    therapist_status = Column(String)
    patient_status = Column(String)

    def __init__(self, id, match_id, patient_id, therapist_id, therapist_status, patient_status):
        self.id = id
        self.match_id = match_id
        self.patient_id = patient_id
        self.therapist_id = therapist_id
        self.therapist_status = therapist_status
        self.patient_status = patient_status

