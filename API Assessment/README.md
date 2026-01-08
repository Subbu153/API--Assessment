# GitHub Repository Insights Manager

This project is a RESTful API service built using FastAPI and PostgreSQL.  
It acts as a bridge between a local database and the GitHub public REST API to fetch, store, update, and manage GitHub repository metadata.

The application demonstrates backend engineering concepts such as strict request/response validation, external API integration, database state management, and automated testing.

## Problem Understanding & Assumptions

### Interpretation
The goal of this assessment is to build a robust backend API that:
- Uses PostgreSQL for persistent state management
- Integrates with an external API
- Exposes exactly four REST endpoints (POST, GET, PUT, DELETE)
- Applies strict validation and proper HTTP status codes
- Includes automated tests and clear documentation

### Assumptions
- The GitHub public REST API is available and reliable.
- No authentication is required for GitHub API usage due to public endpoints.
- The application does not include user authentication or authorization.
- Repository uniqueness is not enforced at the database level.
- Database migrations are intentionally omitted for simplicity.
- Tests reuse the same database instead of a dedicated test database.

## Use Case Description

The application allows users to track GitHub repositories by fetching real-time data from GitHub and storing it locally.  
Users can:
- Add a repository by providing the owner and repository name
- Retrieve stored repository data
- Refresh repository statistics from GitHub
- Delete repositories from the database

This use case represents a real-world backend system that synchronizes external data with internal storage.

## Tech Stack

- **Language:** Python 3.10+
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0
- **Validation:** Pydantic
- **External API:** GitHub REST API
- **Testing:** Pytest, FastAPI TestClient

## Design Decisions

### Project Structure
The project follows a layered architecture:
- `api/` handles routing and request handling
- `schemas/` defines request and response validation
- `models/` contains database models
- `services/` manages external API communication
- `core/` handles configuration and database setup

### Database Design
A single `repositories` table is used to store:
- Repository identifiers
- GitHub statistics (stars, forks, open issues)
- Last fetched timestamp

Indexes are applied on the primary key for efficient retrieval.

### External API Handling
- GitHub API calls are isolated in a service layer
- HTTP timeouts are enforced
- Custom exceptions handle GitHub-specific errors

## API Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| POST | /repositories | Fetch repository data from GitHub and store it |
| GET | /repositories/{id} | Retrieve repository data from the database |
| PUT | /repositories/{id} | Refresh repository data from GitHub |
| DELETE | /repositories/{id} | Delete repository from the database |

## Data Flow

1. Client sends a request to the API.
2. Request data is validated using Pydantic schemas.
3. For POST and PUT requests:
   - The GitHub API is called to fetch repository data.
4. Data is stored or updated in PostgreSQL using SQLAlchemy.
5. Database objects are converted into response schemas.
6. A structured JSON response is returned to the client.

## Testing

Automated tests are written using Pytest and FastAPI TestClient.

Test cases cover:
- Repository creation
- Data retrieval
- Data updates
- Deletion and error handling

All tests pass successfully, ensuring API correctness and stability.

## How to Run the Project

1. Create and activate a virtual environment.
2. Install dependencies:
   pip install -r requirements.txt
3. Configure the database connection in `.env`.
4. Start the server:
   uvicorn app.main:app --reload
5. Access Swagger UI:
   http://127.0.0.1:8000/docs
6. Run tests:
   pytest

