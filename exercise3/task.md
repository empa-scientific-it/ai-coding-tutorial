# Exercise 3: Live Lab Equipment Dashboard (API Client)

## Your Goal

Build a **FastAPI-integrated Streamlit dashboard** that connects to a local mock lab equipment API. 

Instead of reading static data files like in Exercises 1 and 2, your dashboard will interact with a running server to load instruments, make reservations, trigger measurements, poll for execution status, and plot the resulting data.

---

## The API Server

We have provided a mock lab equipment API server in `api_server.py`.

### 1. Start the API Server
In a new terminal window, navigate to `workspace3/` and run:
```bash
uvicorn api_server:app --port 8003 --reload
```
Keep this terminal running.

### 2. Discover the API
Open your browser and navigate to:
```text
http://localhost:8003/docs
```
Explore the Swagger/OpenAPI documentation to see all available endpoints and how they work.

---

## Steps

### 1. Fill out requirements.md
Answer the questions in the template. Think about the requirements for a live interactive dashboard (e.g., how to handle refreshing, how to show live status updates).

### 2. Document the API contract
Create a file named `API_CONTRACT.md` detailing:
- The base URL
- The main endpoints you will use
- The request/response schemas for starting a run and polling status

### 3. Create the API Client
Create `equipment_client.py`. In this file, write helper functions using the `requests` library to talk to the API:
- `list_equipment()`
- `get_equipment(equipment_id)`
- `reserve_equipment(equipment_id, user, date)`
- `start_run(equipment_id, duration, parameters)`
- `get_run_status(job_id)`
- `get_run_result(job_id)`

### 4. Run the Client Tests
Ensure the mock API is running on port 8003, then execute:
```bash
pytest tests/
```
Make sure all client tests pass before continuing!

### 5. Build the Streamlit App
Create `app.py`. Build an interactive dashboard that:
- Displays all equipment and their statuses
- Lets users reserve an available instrument
- Lets users trigger a measurement run (e.g., input duration, target temperature parameters)
- Polls the API status when a run is active (`queued` -> `running` -> `completed`)
- Shows a line chart or plot of the measurement values once the run is complete

### 6. Document and Wrap Up
Create `README.md` with instructions on how to start the mock API server, run the Streamlit app, and run the tests.
