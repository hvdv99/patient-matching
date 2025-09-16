from flask import jsonify

from daos.therapist_dao import TherapistDAO
from db import Session


class Therapist:
    @staticmethod
    def get(t_id):
        session = Session()
        therapist = session.query(TherapistDAO).filter(TherapistDAO.therapist_id == t_id).first()

        if therapist:
            text_out = {
                "therapist_id": therapist.therapist_id,
                "name": therapist.name,
                "practice_since": therapist.practice_since.isoformat(),
                "sex": therapist.sex,
                "date_of_birth": therapist.date_of_birth.isoformat(),
                "address": therapist.address,
                "availability": therapist.nr_available_spots
                }
            session.close()
            return jsonify(text_out), 200
        else:
            session.close()
            return jsonify({'message': f'There is no therapist with id {t_id}'}), 404

    @staticmethod
    def list_therapists():
        """method that lists all therapists"""
        session = Session()
        therapists = session.query(TherapistDAO).all()
        text_out = []
        for therapist in therapists:
            text_out.append({
                "therapist_id": therapist.therapist_id,
                "name": therapist.name,
                "practice_since": therapist.practice_since.isoformat(),
                "sex": therapist.sex,
                "date_of_birth": therapist.date_of_birth.isoformat(),
                "address": therapist.address,
                "nr_available_spots": therapist.nr_available_spots
                }
            )
        session.close()
        return jsonify(text_out), 200
