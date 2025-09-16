import base64
import os
import json
import random
import logging
import sys
from google.cloud import pubsub_v1, bigquery
import functions_framework

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

project_id = os.environ['GOOGLE_CLOUD_PROJECT']
predicted_match_topic = os.environ['PREDICTED_MATCH_TOPIC']

publisher = pubsub_v1.PublisherClient()
bq_client = bigquery.Client()

topic_path = publisher.topic_path(project_id, predicted_match_topic)


def predict_match(patients, therapist):
    """ Predicts if a patient and therapist are a match.

    It is a placeholder for a real prediction model.
    """
    random_index = random.randint(0, len(patients) - 1)
    return random_index


def process_message(event):
    """ Processes a Pub/Sub message.

    It queries BigQuery to get all patients and predicts if a patient and a therapist are a match.
    If they are, it publishes a message with the predicted match.
    """
    try:
        logging.info(f"Received event: {event}")

        # Directly access the message attribute of the event
        if isinstance(event, dict) and 'message' in event:
            pubsub_message = event['message']
            base64_data = pubsub_message['data']
            message_data = base64.b64decode(base64_data).decode('utf-8')
            logging.info(f"Decoded message: {message_data}")

            therapist_data = json.loads(message_data)
            therapist_id = therapist_data["therapist_id"]

            # Query BigQuery for the therapist details
            therapist_query = f"SELECT * FROM `assignment.Therapist` WHERE therapist_id = {therapist_id}"
            therapist = bq_client.query(therapist_query).result().to_dataframe().to_dict('records')[0]

            # Query BigQuery to get all patients
            patient_query = "SELECT * FROM `assignment.Patient`"
            patients = bq_client.query(patient_query).result().to_dataframe().to_dict('records')

            match = predict_match(patients, therapist)
            patient = patients[match]

            predicted_match = {
                "patient_id": patient["patient_id"],
                "therapist_id": therapist_id
            }

            publisher.publish(topic_path, json.dumps(predicted_match).encode('utf-8'))
            logging.info(f"Published predicted match: {predicted_match}")
        else:
            logging.error("No valid message found in the event.")
    except Exception as e:
        logging.error(f"Error processing message: {e}")


# Cloud Function entry point
@functions_framework.cloud_event
def match_prediction(cloud_event):
    process_message(cloud_event.data)
