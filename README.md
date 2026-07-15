# 📦 Real-Time Order Processing Workflow (n8n & Docker)

[![n8n Version](https://img.shields.io/badge/n8n-v2.29.10-orange.svg?style=flat-square&logo=n8n)](https://n8n.io)
[![Docker](https://img.shields.io/badge/Docker-Supported-blue.svg?style=flat-square&logo=docker)](https://www.docker.com)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg?style=flat-square&logo=python)](https://www.python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](#)

A production-ready, containerised workflow for real-time order processing designed for high-volume logistics platforms. 

The workflow is built on **n8n**, containerised with **Docker**, and features local testing environments that simulate Indian business scenarios across different cities (Mumbai, Bengaluru, and Patna).

---

## 📸 Project Screenshots

### Workflow Diagram
![Workflow](screenshots/Workflow.png)

### Docker Containers Running
![Docker](screenshots/Docker.png)

### Successful Workflow Response
![Response](screenshots/Response.png)

---

## 🏗️ Architecture & Workflow Logic

The order processing engine follows a modular, event-driven pattern:

```mermaid
graph TD
    A[Client Orders Ingested] -->|POST Request| B[n8n Webhook Trigger]
    B --> C{Check Payment Status}
    C -->|paid| D[Prepare Success Payload]
    C -->|pending / failed| E[Prepare Failure Alert]
    D --> F[HTTP Request: Send Webhook Notification]
    E --> F
    F --> G[Webhook Response Returned to Client]
    F -.->|Async Notify| H[Mock Notification Receiver Port 5000]
```

1. **Webhook Ingestion**: Real-time order data (JSON payload) is received on `/webhook/1/webhook/orders`.
2. **Validation Router (If Node)**: Orders are processed dynamically. If the status is `paid`, they follow the success path. If `pending` or `failed`, they route to the alert path.
3. **Payload Sanitization (Set Nodes)**: Extracts relevant order details (`order_id`, `amount`, `customer name`, `city`) and formats clean, human-readable notifications.
4. **Outbound Notification (HTTP Request)**: Sends the processed logs/notifications to an external webhook receiver (simulating Slack, Discord, or custom microservices).
5. **Synchronous Acknowledgement**: Returns the validation response status back to the client immediately.

---

## 🇮🇳 Indian Order Test Scenarios

The system includes three distinct scenarios located in `orders.json` for testing:

| Order ID | Customer Name | City | State | Amount | Payment Status | Expected Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ORD-MUM-4921` | Rohan Sharma | Mumbai | Maharashtra | ₹64,899 | `paid` | Success Dispatch & Webhook Notify |
| `ORD-BLR-8830` | Priya Nair | Bengaluru | Karnataka | ₹14,899 | `pending` | Warning Alert & Queue Routing |
| `ORD-PAT-1044` | Amit Kumar | Patna | Bihar | ₹10,480 | `failed` | Critical Failure Alert Trigger |

---

## 📂 Project Structure

```
week-6-order-processing-n8n-docker/
├── screenshots/               # Project run screenshots
│   ├── Workflow.png
│   ├── Docker.png
│   └── Response.png
├── Dockerfile                 # Custom n8n image build configuration
├── docker-compose.yml         # Local stack orchestration (n8n + mock receiver)
├── entrypoint.sh              # Wrapper script to import workflow on first run
├── n8n_workflow.json          # Exported n8n workflow configuration
├── orders.json                # Test dataset (Mumbai, Bengaluru, Patna)
├── test_orders.py             # Python HTTP client to run tests
├── mock_receiver.py           # Python web service logging notifications on port 5000
├── .gitignore                 # Files ignored in repository
└── README.md                  # Documentation (this file)
```

---

## 🚀 Quick Start (Local Setup)

### Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
* Python 3.x installed (for running the local test script).

### Step 1: Spin Up the Stack
Run the following command in the project directory:
```bash
docker compose up --build -d
```
This starts two services in a unified network:
* **n8n (`http://localhost:5678`)**: Auto-imports the order workflow (`n8n_workflow.json`) on startup.
* **Mock Notification Receiver (`http://localhost:5000`)**: Logs out validation receipts and webhook messages sent by n8n.

### Step 2: Activate the Workflow
1. Navigate to **[http://localhost:5678](http://localhost:5678)** in your browser.
2. Open the **"Real-Time Order Processing Workflow"** (automatically imported).
3. Click **"Active"** (toggle in the top-right corner) to enable the production webhook endpoint.

### Step 3: Run the Test Client
Run the helper Python script to stream the three sample orders:
```bash
python test_orders.py
```
You will immediately see client-side success/failure logs in your terminal, and notification details logging live inside the `mock-notification-receiver` container.

---

## 📈 Production Scaling & Deployment Guide

For high-volume production deployments handling millions of orders, scale the architecture as follows:

### 1. Database Scaling (SQLite to PostgreSQL)
Replace SQLite with an external managed database (e.g., AWS Aurora PostgreSQL or Google Cloud SQL) by configuring these environment variables in your n8n container:
```yaml
DB_TYPE: postgresdb
DB_POSTGRESDB_HOST: production-db-host
DB_POSTGRESDB_PORT: 5432
DB_POSTGRESDB_DATABASE: n8n_db
DB_POSTGRESDB_USER: n8n_user
DB_POSTGRESDB_PASSWORD: secure_password
```

### 2. High Availability & Multi-Instance Workers (Queue Mode)
By default, n8n runs in a single-process container. For massive scale:
* Run n8n in **Queue Mode** (separate Main instance from Worker instances).
* Deploy a shared **Redis** cache instance to queue execution jobs.
* Scale Worker containers up or down horizontally based on CPU/Memory load.

Configure workers with:
```yaml
EXECUTIONS_MODE: queue
QUEUE_BULL_REDIS_HOST: redis-host
QUEUE_BULL_REDIS_PORT: 6379
```

---

## 🤝 Acknowledgements

This project was developed and organized with the assistance of Google Antigravity (Gemini CLI) for workflow automation, project organization, documentation improvements, and GitHub repository management.
