# Vehicle Insurance MLOps Platform

An end-to-end MLOps pipeline for vehicle insurance response prediction built using FastAPI, Scikit-learn, Docker, MongoDB, and AWS cloud services.

<p align="center">
  <img src="screenshots/no.png" width="45%" alt="Prediction No"/>
  <img src="screenshots/yes.png" width="45%" alt="Prediction Yes"/>
</p>

---

## Features

- Automated data ingestion from MongoDB
- Data validation and transformation pipeline
- Machine learning model training and evaluation
- Production model storage using AWS S3
- Real-time prediction using FastAPI
- Dockerized deployment workflow
- CI/CD workflow using GitHub Actions
- Modular and scalable project architecture

---

## Tech Stack

### Backend & ML
- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy

### Cloud & DevOps
- Docker
- AWS EC2
- AWS S3
- GitHub Actions

### Database
- MongoDB

---

# Project Architecture

```bash
vehicle-insurance-mlops/
│
├── .github/
│   └── workflows/
│       └── aws.yaml                # GitHub Actions CI/CD workflow
│
├── config/                         # YAML configuration files
│
├── notebook/                       # Research & experimentation notebooks
│
├── src/
│   │
│   ├── components/                 # Core ML pipeline stages
│   │   ├── data_ingestion.py
│   │   ├── data_validation.py
│   │   ├── data_transformation.py
│   │   ├── model_trainer.py
│   │   ├── model_evaluation.py
│   │   └── model_pusher.py
│   │
│   ├── cloud_storage/              # AWS S3 interaction layer
│   │   └── aws_storage.py
│   │
│   ├── configuration/              # DB & AWS connection configuration
│   │   ├── aws_connection.py
│   │   └── mongo_db_connection.py
│   │
│   ├── constants/                  # Global constants & paths
│   │   └── __init__.py
│   │
│   ├── data_access/                # MongoDB data access layer
│   │   └── proj1_data.py
│   │
│   ├── entity/                     # Config and artifact entities
│   │   ├── config_entity.py
│   │   ├── artifact_entity.py
│   │   └── s3_estimator.py
│   │
│   ├── exception/                  # Custom exception handling
│   │
│   ├── logger/                     # Logging utilities
│   │
│   ├── pipeline/                   # Training & prediction pipelines
│   │   ├── training_pipeline.py
│   │   └── prediction_pipeline.py
│   │
│   └── utils/                      # Common utility/helper functions
│
├── static/                         # Static frontend assets (CSS, JS)
│
├── templates/                      # HTML templates for FastAPI frontend
│
├── .dockerignore                   # Docker ignore configuration
├── .gitignore                      # Git ignore rules
├── Dockerfile                      # Docker container configuration
├── README.md                       # Project documentation
├── app.py                          # FastAPI application entry point
├── demo.py                         # Demo / testing script
├── projectflow.txt                 # High-level project workflow notes
├── pyproject.toml                  # Python project configuration
├── requirements.txt                # Python dependencies
├── setup.py                        # Package setup configuration
└── template.py                     # Template/helper script
```

## ML Pipeline

The training workflow includes:

1. Data Ingestion
2. Data Validation
3. Data Transformation
4. Model Training
5. Model Evaluation
6. Model Deployment to AWS S3

---

## Deployment

The application is containerized using Docker and deployed on AWS EC2.

The trained production model is stored and retrieved from AWS S3.

---

## Running Locally

```bash
git clone https://github.com/sanket-pathak/vehicle-insurance-mlops.git

cd vehicle-insurance-mlops

pip install -r requirements.txt

python app.py
```

---

## Future Improvements

- Kubernetes deployment
- Model monitoring and drift detection
- CI/CD enhancement
- Experiment tracking using MLflow

---
