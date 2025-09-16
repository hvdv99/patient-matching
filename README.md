# Repository Overview

This repository contains a collection of services and scripts designed to support a platform with several interfaces and functionalities. Below is a structured description of the repository contents and their purposes.

## Directory Structure
```angular2html
├── cloudbuild.yaml
├── create_tables.sql
├── development/
│ ├── pub_subs_test.ipynb
│ ├── set_env_vars.sh
│ └── set-up-pubsub/
│
├── services/
│ ├── ui/
│ │ └── templates/
│ ├── match-approval/
│ ├── patient-interface/
│ │ ├── resources/
│ │ └── daos/
│ ├── therapist-interface/
│ │ ├── resources/
│ │ └── daos/
│ ├── match-prediction/
│ │ ├── resources/
│ │ └── daos/
│ └── gateway/
│ └── krakend/
```


## Key Components

### Root Level
- **cloudbuild.yaml**: Configuration file for Google Cloud Build.
- **create_tables.sql**: SQL script to create necessary database tables.

### Development
- **pub_subs_test.ipynb**: Jupyter Notebook for testing Pub/Sub functionalities.
- **set_env_vars.sh**: Shell script to set environment variables.
- **set-up-pubsub/**: Contains scripts related to setting up Pub/Sub.

### Services
- **ui/**: User Interface service.
  - **templates/**: Contains HTML templates for various pages.

- **match-approval/**: Service for match approval, deployed as Function as a Service (FaaS).

- **patient-interface/**: Patient interface service.
  - **resources/**: Contains resource handlers.
  - **daos/**: Contains Data Access Objects.

- **therapist-interface/**: Therapist interface service.
  - **resources/**: Contains resource handlers.
  - **daos/**: Contains Data Access Objects.

- **match-prediction/**: Service for match prediction, deployed as Function as a Service (FaaS).
  - **resources/**: Contains resource handlers.
  - **daos/**: Contains Data Access Objects.

- **gateway/**: API gateway configuration.
  - **krakend/**: Contains KrakenD related files.

## Deployment

### Function as a Service (FaaS)
- **match-prediction**
- **match-approval**

### Docker Containers in Cloud Run
- **ui**
- **patient-interface**
- **therapist-interface**
- **gateway**

## Usage

To set up the environment and run the services, follow these steps:

1. **Set up environment variables**:
   ```sh
   source development/set_env_vars.sh

## Authors
- David Pennekamp
- Huub van de Voort
- Peter Haupt
- Roman Nekrasov