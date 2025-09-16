from flask import jsonify

from daos.patient_dao import PatientDAO
from db import Session


class Patient:
    @staticmethod
    def get(p_id):
        session = Session()
        patient = session.query(PatientDAO).filter(PatientDAO.patient_id == p_id).first()

        if patient:
            text_out = {
                "patient_id": patient.patient_id,
                "name": patient.name,
                "date_of_birth": patient.date_of_birth.isoformat(),
                "sex": patient.sex,
                "address": patient.address,
                "marital_status": patient.marital_status
            }
            session.close()
            return jsonify(text_out), 200
        else:
            session.close()
            return jsonify({'message': f'There is no patient with id {p_id}'}), 404

    @staticmethod
    def list():
        """method that lists all patients"""
        session = Session()
        patients = session.query(PatientDAO).all()
        text_out = []
        for patient in patients:
            text_out.append({
                "patient_id": patient.patient_id,
                "name": patient.name,
                "date_of_birth": patient.date_of_birth.isoformat(),
                "sex": patient.sex,
                "address": patient.address,
                "marital_status": patient.marital_status
            })
        session.close()
        return jsonify(text_out), 200



