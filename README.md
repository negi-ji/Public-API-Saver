# Public API Saver

A Python-based project that fetches weather information from a free public API, stores the results in an SQLite database, and tests the application using Pytest.

The project demonstrates API integration, HTTP requests, JSON handling, database operations, and automated testing.

## 1. Project Overview

Public API Saver uses the Open-Meteo API to retrieve current weather information using geographical coordinates.

The fetched information is processed using Python and stored in an SQLite database for future access.

### Key Features

- Fetch weather data using a public REST API.
- Send HTTP GET requests using Python Requests.
- Process API responses in JSON format.
- Store weather records in SQLite.
- Retrieve previously stored weather records.
- Perform automated testing using Pytest.
- Handle API and network errors.
- Optional FastAPI integration to expose the application through HTTP endpoints.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Calling external APIs |
| Open-Meteo | Free weather API |
| SQLite | Database management |
| SQL | Storing and retrieving records |
| Pytest | Automated testing |
| FastAPI (optional) | Creating backend API endpoints |
| Uvicorn (optional) | Running the FastAPI server |

## 3. Project Architecture

### Basic Architecture

```text
Open-Meteo Public API
        |
        v
   Python Requests
        |
        v
   JSON Processing
        |
        v
   SQLite Database
        |
        v
   Stored Weather Data
        |
        v
   Pytest Testing
```

### FastAPI Extended Architecture

```text
Frontend / Client
        |
        v
    FastAPI Server
        |
        v
   Python Functions
        |
        v
  Open-Meteo API
        |
        v
   SQLite Database
```

**Note:** FastAPI is an optional extension. The original project uses Requests, SQLite and Pytest without requiring FastAPI.

## 4. Folder Structure

```text
public-api-saver/
│
├── api.py
├── database.py
├── main.py
├── test_main.py
├── requirements.txt
├── README.md
│
├── server.py          # Optional FastAPI extension
│
└── weather.db         # Automatically generated
```

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### Step 2: Navigate to Project

```bash
cd public-api-saver
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

Linux / macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. Running the Project

Execute the main Python file:

```bash
python main.py
```

The application will:

1. Initialize the SQLite database.
2. Send a GET request to Open-Meteo.
3. Fetch current weather information.
4. Process the JSON response.
5. Store the weather information in SQLite.
6. Display the saved records.

The default coordinates are for Ludhiana, Punjab, India.

## 7. Database Structure

Database name: `weather.db`

Table name: `weather`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| latitude | REAL | Location latitude |
| longitude | REAL | Location longitude |
| temperature | REAL | Temperature in Celsius |
| humidity | REAL | Relative humidity (%) |
| wind_speed | REAL | Wind speed |
| time | TEXT | Weather observation time |

The database is created automatically when the program runs.

## 8. Running Automated Tests

The project contains three Pytest tests.

Execute:

```bash
pytest -v
```

### Test Cases

**Test 1: API Data Fetching**

Checks whether weather information is correctly extracted from the API response.

**Test 2: Database Operations**

Checks whether weather records can be inserted and retrieved from SQLite.

**Test 3: API Error Handling**

Checks whether network errors are correctly raised and handled.

### Expected Test Result

```text
test_main.py::test_fetch_weather PASSED
test_main.py::test_save_weather PASSED
test_main.py::test_api_error PASSED

3 passed
```

The tests use mocking to avoid depending on a real external API connection.

## 9. Optional FastAPI Integration

FastAPI can be added to expose the weather application through HTTP endpoints.

Install:

```bash
pip install fastapi uvicorn
```

Create `server.py` and define these endpoints:

| Endpoint | Method | Function |
|---|---|---|
| `/` | GET | Home page |
| `/weather` | GET | Fetch and save weather |
| `/history` | GET | Retrieve stored records |
| `/docs` | GET | Interactive API documentation |

Run:

```bash
uvicorn server:app --reload
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI provides an interactive interface for testing the backend endpoints.

## 10. Important Concepts Learned

Through this project, the following concepts are demonstrated:

- REST API integration
- HTTP GET requests
- API endpoints
- JSON parsing
- Python functions and modules
- Exception handling
- SQLite database connectivity
- SQL INSERT and SELECT queries
- Automated testing
- Mocking and monkeypatching
- FastAPI fundamentals (optional extension)

## 11. Future Improvements

The project can be extended with:

- Support for multiple cities.
- Historical weather analysis.
- Scheduled API data collection.
- FastAPI backend integration.
- Frontend dashboard using Streamlit.
- Data visualization using Matplotlib.
- Better logging and error handling.
- More automated tests.

## 12. API Documentation

Open-Meteo Official Documentation:

https://open-meteo.com/en/docs

Python Requests:

https://requests.readthedocs.io/

SQLite:

https://docs.python.org/3/library/sqlite3.html

Pytest:

https://docs.pytest.org/

FastAPI:

https://fastapi.tiangolo.com/

---

## Author

**Project:** Public API Saver  
**Language:** Python  
**Database:** SQLite  
**Testing Framework:** Pytest  
**API Provider:** Open-Meteo

A beginner-friendly backend development project demonstrating how external APIs, Python applications, databases, and automated testing work together.
