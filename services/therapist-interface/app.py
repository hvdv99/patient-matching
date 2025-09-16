from flask import Flask, request, jsonify, make_response

from db import Base, engine
from resources.therapist import Therapist
from resources.match import Match

import os
import json
import logging

from google.api_core.exceptions import NotFound
from google.cloud import pubsub_v1
import sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

app = Flask(__name__)
Base.metadata.create_all(engine)

# Environment variables
project_id = os.environ.get('GOOGLE_CLOUD_PROJECT', "vertical-theory-413015")
therapist_available_topic = os.environ.get('THERAPIST_AVAILABLE_TOPIC', 'therapist-available')
predicted_match_subscription = os.environ.get('PREDICTED_MATCH_SUBSCRIPTION', 'predicted-match-therapist')

# Initialize Pub/Sub publisher and subscriber
publisher = pubsub_v1.PublisherClient()
subscriber = pubsub_v1.SubscriberClient()

topic_path = publisher.topic_path(project_id, therapist_available_topic)
subscription_path = subscriber.subscription_path(project_id, predicted_match_subscription)


def ensure_subscription_exists():
    try:
        subscriber.get_subscription(request={"subscription": subscription_path})
        logging.info(f"Subscription {subscription_path} already exists.")
    except NotFound:
        logging.info(f"Subscription {subscription_path} not found. Creating it.")
        topic_path = publisher.topic_path(project_id, "predicted-match")
        subscriber.create_subscription(name=subscription_path, topic=topic_path)
        logging.info(f"Subscription {subscription_path} created.")


# Function to publish therapist availability
@app.route('/set-availability', methods=['POST'])
def publish_availability():
    data = request.json
    therapist_id = data.get('therapist_id')
    availability = data.get('availability')
    message = {
        "therapist_id": therapist_id,
        "availability": availability
    }
    future = publisher.publish(topic_path, json.dumps(message).encode('utf-8'))
    logging.info(f"Published therapist availability: {message} with message ID: {future.result()}")
    return jsonify({"message": "Therapist availability published successfully."}), 200


@app.route('/<int:therapist_id>', methods=['GET'])
def get(therapist_id):
    return Therapist.get(therapist_id)


@app.route('/list', methods=['GET'])
def list_therapists():
    return Therapist.list_therapists()


@app.route('/match/<int:therapist_id>')
def get_matches(therapist_id):
    return Match.list_matches_for_therapist(therapist_id)


@app.route('/handle-match', methods=['POST'])
def approve_match():
    data = request.json
    match_id = data.get('match_id')
    status = data.get('status')

    publish_match_status(match_id=match_id, status_type="therapist_status", status_value=status)

    return {'message': 'published message'}, 200


def publish_match_status(match_id, status_type, status_value):
    message = {
        "match_id": match_id,
        "status_type": status_type,
        "status_value": status_value
    }
    publisher = pubsub_v1.PublisherClient()
    topic_path_match = publisher.topic_path(project_id, 'predicted-match')
    future = publisher.publish(topic_path_match, json.dumps(message).encode('utf-8'))
    logging.info(f"Published message ID: {future.result()}")


if __name__ == '__main__':
    # Keep the main thread alive to listen for messages
    app.run(port=5001, host='0.0.0.0', debug=True)
    logging.basicConfig(level=logging.INFO)
