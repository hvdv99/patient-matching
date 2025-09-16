from flask import Flask, request, jsonify, make_response
from db import Base, engine

import os
import logging
import sys
import json

from google.cloud import pubsub_v1
from google.api_core.exceptions import NotFound

from resources.patient import Patient
from resources.match import Match

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

app = Flask(__name__)
Base.metadata.create_all(engine)

# Environment variables
project_id = os.environ.get('GOOGLE_CLOUD_PROJECT', "vertical-theory-413015")
predicted_match_subscription = os.environ.get('PREDICTED_MATCH_SUBSCRIPTION', 'predicted-match-patient')

# Initialize Pub/Sub publisher and subscriber
subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(project_id, predicted_match_subscription)
publisher = pubsub_v1.PublisherClient()

def ensure_subscription_exists():
    try:
        subscriber.get_subscription(request={"subscription": subscription_path})
        logging.info(f"Subscription {subscription_path} already exists.")
    except NotFound:
        logging.info(f"Subscription {subscription_path} not found. Creating it.")
        topic_path = publisher.topic_path(project_id, "predicted-match")
        subscriber.create_subscription(name=subscription_path, topic=topic_path)
        logging.info(f"Subscription {subscription_path} created.")


@app.route('/list', methods=['GET'])
def list_patients():
    return Patient.list()


@app.route('/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    return Patient.get(patient_id)


@app.route('/match/<int:patient_id>')
def get_match(patient_id):
    return Match.list_match_for_patient(patient_id)


# Function to handle match requests
@app.route('/handle-match', methods=['POST'])
def handle_match():
    data = request.json
    match_id = data.get('match_id')
    status = data.get('status')

    publish_match_status(match_id=match_id, status_type="patient_status", status_value=status)

    return jsonify({'message': 'published message'}), 200


def publish_match_status(match_id, status_type, status_value):
    message = {
        "match_id": match_id,
        "status_type": status_type,
        "status_value": status_value
    }
    topic_path_match = publisher.topic_path(project_id, 'predicted-match')
    future = publisher.publish(topic_path_match, json.dumps(message).encode('utf-8'))
    print(f"Published message ID: {future.result()}")


if __name__ == '__main__':
    app.run(port=5002, host='0.0.0.0', debug=True)
