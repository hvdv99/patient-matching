from flask import jsonify
from sqlalchemy.orm import aliased
from sqlalchemy import and_, func
from daos.match_dao import MatchDAO
from db import Session


class Match:

    @staticmethod
    def list_match_for_patient(patient_id):
        """method that returns a match between a patient and a therapist. From all matches it takes the match with
        the most recent timestamp. """
        session = Session()

        # Subquery to get the latest timestamp for each match_id
        subquery = session.query(
            MatchDAO.match_id,
            func.max(MatchDAO.timestamp).label('max_timestamp')
        ).filter(MatchDAO.patient_id == patient_id).group_by(MatchDAO.match_id).subquery()

        # Alias for the subquery to join with the main table
        alias_subquery = aliased(subquery, name='alias_subquery')

        # Main query to get the most recent matches for each match_id
        matches = session.query(MatchDAO).join(
            alias_subquery,
            and_(
                MatchDAO.match_id == alias_subquery.c.match_id,
                MatchDAO.timestamp == alias_subquery.c.max_timestamp
            )
        ).filter(MatchDAO.patient_id == patient_id).all()

        # Formatting the output
        text_out = []
        for match in matches:
            text_out.append({
                "match_id": match.match_id,
                "patient_id": match.patient_id,
                "therapist_id": match.therapist_id,
                "therapist_status": match.therapist_status,
                "patient_status": match.patient_status,
                "timestamp": match.timestamp.isoformat()
            })
        session.close()
        if text_out:
            return jsonify(text_out), 200
        else:
            return jsonify({'message': f'There are no matches for patient with id {patient_id}'}), 404


if __name__ == '__main__':
    print(Match.list_matches_for_patient(5))
