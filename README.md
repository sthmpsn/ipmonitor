# ipmonitor
A lightweight Python application that monitors a machine’s external IP address and sends a notification to a Discord channel whenever it changes. Containerized with Docker for secure and portable deployment.

---

## Features

- Monitors external IP at configurable intervals (`CHECK_INTERVAL`)  
- Sends notifications to a Discord webhook on IP changes  
- Stores the last IP in a persistent Docker volume (`/data/last_ip.txt`)  
- Runs as a **non-root user** for enhanced security  
- Fully configurable via `.env` file  
- Easy deployment using **Docker Compose**

---

## Prerequisites

- Docker & Docker Compose installed  
- Discord webhook URL  

---

## Installation

1. **Clone the repository**:

```bash
git clone <repo_url>
cd ipmonitor
```

2. **Create .env for secrets**:

```bash
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR_WEBHOOK_HERE
CHECK_INTERVAL=300
```

## Running the Application

### Build and run the container:

```bash
docker compose down
docker compose build --no-cache
docker compose up -d
```

### Check logs:
```bash
docker compose logs -f
```
### Force an IP change event (for testing Discord notifications):
```bash
docker compose exec ipmonitor rm /data/last_ip.txt
```

### Manage the container
- View logs:
```bash
docker compose logs -f
```
- Stop containers:
```bash
docker compose down
```
- Rebuild after code changes:
```bash
docker compose build --no-cache
docker compose up -d
```
- Restart after .env changes:
```bash
docker compose restart
```

## Secturity Notes
- Application runs as non-root user `appuser`
- `.env` stores secrets; ensure permissions:
```bash
chmod 600 .env
```
- IP state persists in a Docker volume `ipmonitor-data`

## File Overview
- `ipmonitor.py` → Python application code
- `requirements.txt` → Python dependencies
- `Dockerfile` → Container definition
- `docker-compose.yml` → Service orchestration
- `.env` → Environment variables / secrets

