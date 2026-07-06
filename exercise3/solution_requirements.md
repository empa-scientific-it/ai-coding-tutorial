# Solution Requirements — Exercise 3

## Objective

Build a web application that connects to the live laboratory equipment API:

```text
https://ai-coding.app.empa.ch/lab-equipment
```

The application should allow users to discover equipment, make reservations, start measurements, monitor progress, and view results.

---

## Learning Outcomes

The solution should demonstrate:

- REST API consumption
- OpenAPI / Swagger exploration
- Dynamic user interfaces
- State management
- Polling long-running jobs
- SQLite persistence
- Automated testing

---

## Core Requirements

### API Discovery

Include documentation describing the discovered API contract.

Document:

- endpoints used
- request payloads
- response structures
- important status codes

---

### Live API Integration

The application must consume the live API you must find the endpoint documentation and include it.

### Backend

A backend application must:

- communicate with the live API
- validate incoming data
- handle errors gracefully
- provide routes/services used by the frontend

---

### Interactive Interface

Users must be able to:

- view equipment
- inspect equipment details
- create reservations
- start measurements
- view progress
- view results

The UI should update dynamically without requiring full page reloads.

---

### State Management & Polling

The application must maintain state such as:

- selected equipment
- active job
- loaded results

Measurement jobs must be polled until they reach:

```text
completed
```

or

```text
failed
```

---

### Result Handling

Results must be displayed to the user.

The application must correctly handle:

```http
409 Conflict
```

when results are not yet available.

---

### Database

Use SQLite to persist application activity.

Examples:

- equipment viewed
- reservations created
- runs started
- runs completed
- results fetched

A history view or endpoint should expose recent activity.

---

### Testing

A dedicated test directory must be present.

Tests should cover:

- API integration logic
- validation logic
- database functionality

External API calls should be mocked where appropriate.

---

## Documentation

The project should include:

### README

Containing:

- project overview
- setup instructions
- run instructions
- architecture summary
- external API URL

### API Notes

Documentation summarizing the external API.


## Definition of Done

A solution is complete when:

- equipment is loaded from the live API
- details can be viewed
- reservations work
- measurement runs work
- polling is implemented
- results are displayed
- activity is stored in SQLite
- tests are included
- documentation is included
