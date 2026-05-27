# PinSight

PinSight is a Pinterest-inspired full-stack portfolio project built to demonstrate backend engineering, cloud storage, data modeling, event tracking, recommendations, Dockerized development, and CI/CD practices.

Users can create pins, upload images, organize pins into boards, save pins, view personalized recommendations, and track activity through analytics.

---

## Why I Built This

I built PinSight to strengthen my experience with the kinds of engineering problems used in modern product platforms:

- designing REST APIs
- building authenticated backend services
- modeling relational data
- storing and serving images
- tracking user events
- creating simple recommendation logic
- containerizing a full-stack application
- using CI to validate backend setup
- deploying cloud-ready services

The project is intentionally inspired by product discovery platforms, but implemented as a smaller portfolio application with a focus on clean backend architecture and practical engineering.

---

## Features

### Authentication

- User registration
- User login
- JWT-based authentication
- Protected routes for user-specific actions

### Pins

- Create pins
- View public feed
- Search pins by keyword
- Filter pins by tag
- Upload images for pins
- Store images locally or in AWS S3

### Boards

- Create boards
- View existing boards
- Save pins into boards
- View pins saved inside a specific board

### Recommendations

- Personalized recommendations based on saved pin tags
- Popular pins based on save count
- Explainable recommendation output with matched tags and score

### Analytics

- Event tracking for user actions
- Analytics summary for:
  - total events
  - boards created
  - pins created
  - pins saved
  - searches performed
  - pins viewed

### DevOps / Engineering

- Dockerized FastAPI backend
- Dockerized PostgreSQL database
- Automatic Alembic migrations on container startup
- GitHub Actions CI
- Environment-based configuration
- Local and AWS S3 storage abstraction

---

## Tech Stack

### Backend

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT authentication
- Bcrypt password hashing
- AWS S3 via Boto3
- Docker
- Docker Compose

### Frontend

- React
- Vite
- React Router
- CSS

### CI/CD

- GitHub Actions
- PostgreSQL service container
- Alembic migration validation

---

## Architecture Overview

```text
React Frontend
     |
     | HTTP / REST API
     v
FastAPI Backend
     |
     | SQLAlchemy ORM
     v
PostgreSQL Database

FastAPI Backend
     |
     | Storage abstraction
     v
Local uploads OR AWS S3

FastAPI Backend
     |
     | Event records
     v
Analytics + Recommendation Logic
```

---

## Project Structure

```text
PinSight/
├── .github/
│   └── workflows/
│       └── backend-ci.yml
├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── entrypoint.sh
│   ├── requirements.txt
│   ├── .env.example
│   └── .env.docker.example
└── frontend/
    ├── src/
    │   ├── api/
    │   ├── components/
    │   ├── pages/
    │   ├── App.jsx
    │   └── styles.css
    └── package.json
```

---

## Backend API Highlights

### Auth

```text
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/auth/me
```

### Pins

```text
POST   /api/v1/pins
GET    /api/v1/pins
GET    /api/v1/pins/my
GET    /api/v1/pins/{pin_id}
PATCH  /api/v1/pins/{pin_id}
DELETE /api/v1/pins/{pin_id}
POST   /api/v1/pins/{pin_id}/image
```

### Boards

```text
POST   /api/v1/boards
GET    /api/v1/boards
GET    /api/v1/boards/{board_id}
PATCH  /api/v1/boards/{board_id}
DELETE /api/v1/boards/{board_id}
GET    /api/v1/boards/{board_id}/pins
```

### Saved Pins

```text
POST   /api/v1/pin-saves
GET    /api/v1/pin-saves/my
DELETE /api/v1/pin-saves/{pin_save_id}
```

### Recommendations

```text
GET /api/v1/recommendations/me
GET /api/v1/recommendations/popular
```

### Analytics

```text
GET /api/v1/analytics/me/summary
GET /api/v1/events/my
```

---

## Running the Project Locally with Docker

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PinSight.git
cd PinSight
```

### 2. Create Docker environment file

```bash
cd backend
cp .env.docker.example .env.docker
```

### 3. Start backend and database

```bash
docker-compose up --build
```

This starts:

- FastAPI backend on `http://localhost:8000`
- PostgreSQL database in Docker

The backend entrypoint waits for PostgreSQL, runs Alembic migrations automatically, and starts Uvicorn.

### 4. Open API documentation

```text
http://localhost:8000/docs
```

---

## Running the Frontend

Open a second terminal:

```bash
cd PinSight/frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

---

## Environment Variables

The backend uses environment variables for database, authentication, storage, and AWS configuration.

Example:

```env
APP_NAME=PinSight
APP_ENV=development
API_V1_PREFIX=/api/v1

DATABASE_URL=postgresql+psycopg://pinsight_user:pinsight_password@db:5432/pinsight_db

JWT_SECRET_KEY=replace-with-your-own-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

UPLOAD_DIR=uploads
PUBLIC_BASE_URL=http://localhost:8000

STORAGE_PROVIDER=local

AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=ca-central-1
AWS_S3_BUCKET_NAME=
AWS_S3_PUBLIC_BASE_URL=
```

For local file storage:

```env
STORAGE_PROVIDER=local
```

For AWS S3:

```env
STORAGE_PROVIDER=s3
```

---

## AWS S3 Image Uploads

PinSight supports two image storage providers:

```text
local
s3
```

When using S3, uploaded pin images are stored in an S3 bucket and the public image URL is saved to the pin record.

The storage layer is abstracted so the rest of the application does not need to know whether images are stored locally or in S3.

Example S3-related configuration:

```env
STORAGE_PROVIDER=s3
AWS_REGION=ca-central-1
AWS_S3_BUCKET_NAME=your-bucket-name
AWS_S3_PUBLIC_BASE_URL=https://your-bucket-name.s3.ca-central-1.amazonaws.com
```

---

## GitHub Actions CI

The backend CI workflow runs on push and pull requests.

It performs the following checks:

- checks out the repository
- installs Python 3.12
- installs backend dependencies
- starts a PostgreSQL service container
- verifies the FastAPI app imports successfully
- runs Alembic migrations
- verifies required database tables exist

Workflow file:

```text
.github/workflows/backend-ci.yml
```

---

## Demo Flow

A simple demo flow for the project:

1. Register a user
2. Log in
3. Create a board
4. Create a pin
5. Upload an image
6. View the public feed
7. Save a pin to a board
8. View the board detail page
9. View recommendations
10. View analytics summary

---

## What I Learned

While building PinSight, I practiced:

- designing modular FastAPI applications
- separating routes, schemas, services, and models
- using SQLAlchemy relationships and Alembic migrations
- implementing JWT authentication
- enforcing ownership checks for protected resources
- working with PostgreSQL in Docker
- uploading files locally and to AWS S3
- creating a storage abstraction layer
- tracking user events for analytics
- implementing a simple recommendation engine
- setting up Docker Compose for local development
- automating backend validation with GitHub Actions

---

## Future Improvements

Planned improvements include:

- improve frontend auth state management
- add saved pin removal from board view
- show saved pin counts on board cards
- add pagination to feeds
- add richer recommendation scoring
- add unit and integration tests
- deploy backend to AWS
- deploy frontend to Vercel or Netlify
- add CloudFront or signed URLs for production image delivery

---

## Screenshots

Add screenshots here after running the app locally.

Suggested screenshots:

```text
1. Home feed
2. Login page
3. Create pin page
4. Boards page
5. Board detail page
6. Recommendations page
7. Analytics page
8. Swagger API docs
9. GitHub Actions passing
```

---

## Status

PinSight is currently a portfolio/demo project focused on backend engineering, cloud storage, and full-stack product development.