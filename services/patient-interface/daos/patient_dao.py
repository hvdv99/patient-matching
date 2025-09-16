from sqlalchemy import Column, String, Integer, Date

from db import Base


class PatientDAO(Base):
    __tablename__ = 'Patient'
    patient_id = Column(Integer, primary_key=True)
    name = Column(String)
    date_of_birth = Column(Date)
    sex = Column(String)
    address = Column(String)
    marital_status = Column(String)

    def __init__(self, patient_id, name, date_of_birth, sex, address, marital_status):
        self.patient_id = patient_id
        self.name = name
        self.date_of_birth = date_of_birth
        self.sex = sex
        self.address = address
        self.marital_status = marital_status
