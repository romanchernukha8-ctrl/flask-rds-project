# Flask DevOps API with AWS RDS (PostgreSQL)

Production-ready Flask API containerized with Docker and designed for deployment on AWS
Simple REST API built with Flask, connected to AWS RDS PostgreSQL.
Includes authentication via API token, Docker support, and healthcheck endpoint.

---

## Description

This project demonstrates:

* Flask API development
* PostgreSQL connection via AWS RDS
* Environment variables management (.env)
* Token-based authentication
* Docker containerization
* Basic DevOps practices

---

## Technologies

* Python
* Flask
* PostgreSQL (AWS RDS)
* psycopg2
* Docker
* Docker Compose
* python-dotenv

---

## Architecture

Developer
↓
Flask API
↓
AWS RDS (PostgreSQL)

---

## Project Structure

```
flask-rds-project/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── db.py
│   ├── auth.py
│
├── .env
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── run.py
└── README.md
```

---

## Environment Variables (.env)

Create `.env` file:

```
DB_HOST=your-rds-endpoint
DB_USER=postgres
DB_PASSWORD=your_password
DB_NAME=lesson_db
DB_PORT=5432

API_TOKEN=your_secret_token
JWT_SECRET_KEY=your_secret_key
```

---

## How to Run

### Local run

```bash
python run.py
```

### Docker run

```bash
docker compose up --build
```

---

## API Endpoints

### GET /products

Get all products.

Header:

```bash
Authorization: Bearer your_token
```

---

### GET /health

Healthcheck endpoint.

Response:

```json
{
  "status": "ok"
}
```

