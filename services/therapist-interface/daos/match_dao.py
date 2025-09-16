from sqlalchemy import Column, String, Integer, DateTime

from db import Base


class MatchDAO(Base):
    __tablename__ = 'Match'
    match_id = Column(String, primary_key=True)
    patient_id = Column(Integer)
    therapist_id = Column(Integer)
    therapist_status = Column(String)
    patient_status = Column(String)
    timestamp = Column(DateTime)

    def __init__(self, match_id, patient_id, therapist_id, therapist_status, patient_status, timestamp):
        self.match_id = match_id
        self.patient_id = patient_id
        self.therapist_id = therapist_id
        self.therapist_status = therapist_status
        self.patient_status = patient_status
        self.timestamp = timestamp
