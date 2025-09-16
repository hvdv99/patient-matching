import base64
import os
import json
import uuid
import logging
import sys
from datetime import datetime
from google.cloud import pubsub_v1, bigquery
import functions_framework
import pandas as pd

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

project_id = os.environ['GOOGLE_CLOUD_PROJECT']
bq_client = bigquery.Client()

dataset_id = "assignment"
table_id = "Match"
table_ref = f"{project_id}.{dataset_id}.{table_id}"


def generate_match_id():
    """Generates a unique match ID"""
    query = f"""
    SELECT MAX(match_id) as max_id FROM `{table_ref}`
    """
    result = bq_client.query(query).result().to_dataframe()
    max_id = result['max_id'][0]
    return int(max_id + 1) if pd.notna(max_id) else 1


def write_match_to_bigquery(match):
    try:
        match_id = str(uuid.uuid4())
        rows_to_insert = [
            {
                "match_id": match_id,
                "patient_id": int(match["patient_id"]),
                "therapist_id": int(match["therapist_id"]),
                "therapist_status": "pending",
                "patient_status": "pending",
                "timestamp": datetime.utcnow().isoformat()
            }
        ]
        errors = bq_client.insert_rows_json(table_ref, rows_to_insert)
        if errors:
            logging.error(f"Failed to insert rows into BigQuery: {errors}")
        else:
            logging.info(f"Match inserted successfully into BigQuery: {match}")
    except Exception as e:
        logging.error(f"Error writing match to BigQuery: {e}")


def update_match_status(match_update):
    try:
        match_id = match_update['match_id']

        # Fetch the existing match details to preserve the statuses
        query = f"""
        SELECT patient_id, therapist_id, therapist_status, patient_status
        FROM `{table_ref}`
        WHERE match_id = @match_id
        ORDER BY timestamp DESC
        LIMIT 1
        """
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("match_id", "STRING", match_id)
            ]
        )
        query_job = bq_client.query(query, job_config=job_config)
        result = query_job.result().to_dataframe()

        if result.empty:
            logging.error(f"No existing match found for match_id: {match_id}")
            return

        patient_id = int(result['patient_id'][0])
        therapist_id = int(result['therapist_id'][0])
        therapist_status = result['therapist_status'][0]
        patient_status = result['patient_status'][0]

        # Update the status based on the incoming update
        if match_update['status_type'] == 'therapist_status':
            therapist_status = match_update['status_value']
        elif match_update['status_type'] == 'patient_status':
            patient_status = match_update['status_value']

        rows_to_insert = [
            {
                "match_id": match_id,
                "patient_id": patient_id,
                "therapist_id": therapist_id,
                "therapist_status": therapist_status,
                "patient_status": patient_status,
                "timestamp": datetime.utcnow().isoformat()
            }
        ]
        errors = bq_client.insert_rows_json(table_ref, rows_to_insert)
        if errors:
            logging.error(f"Failed to insert status update into BigQuery: {errors}")
        else:
            logging.info(f"Status updated successfully in BigQuery: {match_update}")
    except Exception as e:
        logging.error(f"Error updating match status: {e}")


def process_message(event):
    try:
        logging.info(f"Received event: {event}")

        if isinstance(event, dict) and 'message' in event:
            pubsub_message = event['message']
            base64_data = pubsub_message['data']
            message_data = base64.b64decode(base64_data).decode('utf-8')
            logging.info(f"Decoded message: {message_data}")

            match_event = json.loads(message_data)

            if 'match_id' in match_event:
                update_match_status(match_event)
            else:
                write_match_to_bigquery(match_event)
        else:
            logging.error("No valid message found in the event.")
    except Exception as e:
        logging.error(f"Error processing message: {e}")


# Cloud Function entry point
@functions_framework.cloud_event
def match_approval(cloud_event):
    process_message(cloud_event.data)
