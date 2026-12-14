
# API Rate Manager

## Project Overview

API Rate Manager is a Python-based project that controls the number of API requests a client can send within a specific time period.

It helps prevent excessive API requests by allowing or blocking requests based on predefined rate limits.

## Objectives

- Control API request limits for each client.
- Prevent excessive API usage.
- Compare different rate-limiting algorithms.
- Demonstrate the Fixed Window boundary problem.
- Provide a dashboard to monitor requests.

## Algorithms Implemented

### 1. Fixed Window Counter
Counts requests within a fixed time window. It is simple and efficient but can allow a sudden burst of requests at window boundaries.

### 2. Sliding Window Counter
Uses the previous and current window request counts to estimate the request rate and reduce boundary bursts.

### 3. Token Bucket
Maintains a bucket of tokens. Each request consumes one token, and tokens are refilled over time.

## Technologies Used

- Python 3.12
- FastAPI
- Streamlit
- Pandas
- Requests
- Matplotlib
- Pytest
- VS Code

## Project Structure

```text
API-Rate-Manager/
│
├── backend/
│   ├── main.py
│   └── algorithms.py
│
├── frontend/
│   └── dashboard.py
│
├── benchmark/
│   └── benchmark.py
│
├── tests/
│   └── test_algorithms.py
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/API-Rate-Manager.git
```

Move into the project folder:

```bash
cd API-Rate-Manager
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## How to Run the Project

### Step 1: Start the Backend

Open the VS Code terminal and run:

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Backend API:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### Step 2: Start the Dashboard

Open a second terminal and run:

```bash
python -m streamlit run frontend/dashboard.py
```

Dashboard:

http://localhost:8501

## API Endpoint

**POST /request**

Example request:

```json
{
  "client_id": "user1",
  "algorithm": "fixed",
  "limit": 5,
  "window": 10,
  "timestamp": 1
}
```

The API returns whether the request is allowed or blocked.

## Benchmark Testing

Run the benchmark using:

```bash
python benchmark/benchmark.py
```

The benchmark sends 50 requests around a fixed-window boundary and compares the number of allowed and blocked requests across the three algorithms.

Add your actual benchmark results here after running the benchmark.

## Time Complexity

| Algorithm | Time Complexity | Space per Client |
|---|---|---|
| Fixed Window Counter | O(1) | O(1) |
| Sliding Window Counter | O(1) | O(1) |
| Token Bucket | O(1) | O(1) |

## Future Enhancements

- Redis-based distributed rate limiting.
- Authentication using API keys.
- Real-time analytics and graphs.
- Persistent storage of request history.
- Support for multiple API clients.

## Author

Developed as an individual software project.

## License

This project is created for educational purposes.
