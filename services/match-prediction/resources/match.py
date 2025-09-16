from datetime import datetime

from flask import jsonify

from daos.patient_dao import MatchDAO
from db import Session


class Patient:
    @staticmethod
    def get(m_id):
        session = Session()
        match = session.query(MatchDAO).filter(MatchDAO.match_id == m_id).first()

        if match:
            text_out = {
                "match_id": match.match_id,
                "patient_id": match.patient_id,
                "therapist_id": match.therapist_id,
                "therapist_status": match.therapist_status,
                "patient_status": match.patient_status
            }

            session.close()
            return jsonify(text_out), 200
        else:
            session.close()
            return jsonify({'message': f'There is no match with id {m_id}'}), 404

    @staticmethod
    def list():
        """method that lists all matches"""
        session = Session()
        matches = session.query(MatchDAO).all()
        text_out = []
        for match in matches:
            text_out.append({
                "match_id": match.match_id,
                "patient_id": match.patient_id,
                "therapist_id": match.therapist_id,
                "therapist_status": match.therapist_status,
                "patient_status": match.patient_status
            })
        session.close()
        return jsonify(text_out), 200
