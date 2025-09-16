import os
import sys
import requests
import logging

from flask import request, Flask, render_template, url_for, redirect, flash

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

# Flask constructor
app = Flask(__name__)
app.secret_key = '123'

GATEWAY_URL = os.environ.get('GATEWAY_URL', 'http://localhost:8080')

@app.route("/", methods=["GET"])
def home():
    return render_template("user-type.html")


@app.route("/patient", methods=["GET", "POST"])
def patient():
    if request.method == 'GET':
        patients = requests.get(GATEWAY_URL + '/patient/list')
        if patients.status_code == 200:
            patients = patients.json().get('patients', [])
        return render_template("patient.html", patients=patients)

    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        return redirect(url_for('homepage', user_type='patient', id=patient_id))


@app.route("/therapist", methods=["GET", "POST"])
def therapist():
    if request.method == 'GET':
        therapists = requests.get(GATEWAY_URL + '/therapist/list')
        if therapists.status_code == 200:
            therapists = therapists.json().get('therapists', [])
        else:
            therapists = []

        return render_template("therapist.html", therapists=therapists)

    if request.method == 'POST':
        therapist_id = request.form.get('therapist_id')
        return redirect(url_for('homepage', user_type='therapist', id=therapist_id))


@app.route('/homepage/<string:user_type>/<int:id>', methods=['GET', 'POST'])
def homepage(user_type, id):
    record = None
    get_matches = []

    if user_type == 'patient':
        response = requests.get(f"{GATEWAY_URL}/patient/{id}")
        if response.status_code == 200:
            record = response.json()

        match_response = requests.get(f"{GATEWAY_URL}/patient/match/{id}")
        if match_response.status_code == 200:
            get_matches = match_response.json().get('patient_matches', [])

    elif user_type == 'therapist':
        response = requests.get(f"{GATEWAY_URL}/therapist/{id}")
        if response.status_code == 200:
            record = response.json()

        match_response = requests.get(f"{GATEWAY_URL}/therapist/match/{id}")
        if match_response.status_code == 200:
            get_matches = match_response.json().get('therapist_matches', [])

    if request.method == 'GET':
        return render_template('interface.html', record=record, get_matches=get_matches)

    if request.method == 'POST':
        m_id = request.form.get('match_id')
        data = {
            'match_id': m_id,
            'status': 'accepted'
        }

        if user_type == 'patient':
            response = requests.post(f"{GATEWAY_URL}/patient/handle-match", json=data)
        elif user_type == 'therapist':
            response = requests.post(f"{GATEWAY_URL}/therapist/handle-match", json=data)

        if response.status_code == 200:
            flash('Match accepted', 'success')
            return redirect(url_for('homepage', user_type=user_type, id=id))

    # Fallback return if POST request is not successful
    flash('An error occurred. Please try again.', 'error')
    return redirect(url_for('homepage', user_type=user_type, id=id))


@app.route('/set-availability', methods=['POST'])
def set_availability():
    therapist_id = request.form.get('therapist_id')
    availability = request.form.get('availability') == 'True'

    if not therapist_id or availability is None:
        flash('Invalid input', 'error')
        return redirect(url_for('homepage', user_type='therapist', id=therapist_id))

    message = {
        "therapist_id": therapist_id,
        "availability": availability
    }

    try:
        response = requests.post(f"{GATEWAY_URL}/set-availability", json=message)
        response.raise_for_status()  # Raise an exception for HTTP errors
        flash('Availability status updated successfully.', 'success')
    except requests.exceptions.RequestException as e:
        flash(f'Error updating availability status: {e}', 'error')

    return redirect(url_for('homepage', user_type='therapist', id=therapist_id))


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5005)), host="0.0.0.0", debug=True)
