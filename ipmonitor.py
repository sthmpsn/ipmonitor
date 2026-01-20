#!/usr/bin/env python3

import os
import time
import logging
import requests
from pathlib import Path

# ======================
# Configuration
# ======================
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))  # seconds
IP_API_URL = os.getenv("IP_API_URL", "https://api.ipify.org")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
ENSHROUDED_PORT = os.getenv("ENSHROUDED_PORT", "15069")

STATE_FILE = Path(os.getenv("STATE_FILE", "/data/last_ip.txt"))

# ======================
# Logging
# ======================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ======================
# Validation
# ======================
if not DISCORD_WEBHOOK_URL:
    logging.error("DISCORD_WEBHOOK_URL is not set")
    exit(1)

# ======================
# Helper Functions
# ======================
def get_external_ip() -> str:
    response = requests.get(IP_API_URL, timeout=10)
    response.raise_for_status()
    return response.text.strip()

def load_last_ip() -> str | None:
    if STATE_FILE.exists():
        return STATE_FILE.read_text().strip()
    return None

def save_last_ip(ip: str) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(ip)

def notify_discord(old_ip: str | None, new_ip: str) -> None:
    message = (
        f"🌐 **External IP Address Changed**\n"
        f"Old IP: `{old_ip or 'N/A'}{':' + ENSHROUDED_PORT if old_ip else ''}`\n"
        f"New IP: `{new_ip}:{ENSHROUDED_PORT}`"
    )

    payload = {"content": message}

    response = requests.post(
        DISCORD_WEBHOOK_URL,
        json=payload,
        timeout=10,
    )
    response.raise_for_status()

# ======================
# Main Loop
# ======================
def main():
    logging.info("IP Monitor started")

    while True:
        try:
            current_ip = get_external_ip()
            last_ip = load_last_ip()

            if current_ip != last_ip:
                logging.info("IP change detected: %s -> %s", last_ip, current_ip)
                notify_discord(last_ip, current_ip)
                save_last_ip(current_ip)
            else:
                logging.debug("No IP change")

        except Exception as e:
            logging.exception("Error during IP check: %s", e)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
