# FastAPI Authentication Server

Built with FastAPI, PostgreSQL, SQLAlchemy, Redis, JWT authentication, Argon2 password hashing, and Docker.

A secure authentication service designed to manage user identity, credential verification, and protected API access. The application provides a centralized authentication layer that can be integrated into larger backend systems, microservices, or SaaS platforms.

## Features

- User registration and login
- JWT-based authentication
- Argon2 password hashing
- Protected API routes
- UUID-based user management
- PostgreSQL persistence with SQLAlchemy ORM
- Redis integration
- Input validation and error handling
- Environment-based configuration
- Dockerized development and deployment

## Architecture Overview

- **Backend:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT access tokens
- **Password Security:** Argon2
- **Caching / State Management:** Redis
- **Deployment:** Docker-ready

## Project Structure

```text
backend/
│── app/
│   ├── api/
│   ├── auth/
│   ├── db/
│   ├── models/
│   ├── services/
│   ├── schemas/
│   └── main.py
│── docker/
│── requirements.txt
│── .env.example
│── docker-compose.yml
│── README.md
```

## Authentication Flow

1. User registers with email and password.
2. Password is securely hashed using Argon2 before storage.
3. User logs in with valid credentials.
4. Server generates and returns a JWT access token.
5. Protected endpoints require a valid JWT.
6. User identity is extracted from the verified token before granting access.

## Security Highlights

- Passwords are never stored in plain text.
- Argon2 hashing is used for secure credential storage.
- JWTs are verified before accessing protected resources.
- UUIDs are used for user identifiers.
- Sensitive configuration is stored in environment variables.
- Authentication logic is centralized and reusable across services.

## Getting Started

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start PostgreSQL and Redis

```bash
docker-compose up -d
```

### Run Database Migrations

```bash
alembic upgrade head
```

### Start the Server

```bash
uvicorn app.main:app --reload
```

Server runs at:

```text
http://localhost:8000
```

## Common Use Cases

- Authentication microservices
- SaaS platforms
- Internal business applications
- API gateways requiring centralized identity management
- Backend systems requiring secure user authentication

## Future Enhancements

- Refresh token rotation
- Multi-factor authentication (MFA)
- Role-based access control (RBAC)
- OAuth2 and social login providers
- Account recovery workflows
- Audit logging and security monitoring

## License

MIT License
