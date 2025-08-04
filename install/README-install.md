# GPOAI Installation Guide

This document provides a brief overview of how to install the
GPOAI system on a local machine. The project is designed to run
entirely offline using containerised services.

## Prerequisites

* **Docker** and **Docker Compose** installed on your machine.
* On Windows, **PowerShell** is required to run the agent scripts.

## Quick Start

1. Copy `.env.example` to `.env` and adjust values if necessary.
2. Run the installation script (on Windows):

   ```powershell
   .\setup.ps1
   ```

3. Start the services with Docker Compose:

   ```bash
   docker-compose up --build
   ```

The backend will be available at `http://localhost:8000` and the AI
engine at `http://localhost:8001`.

## Removing the System

To stop and remove the containers run:

```bash
docker-compose down
```

On Windows you can execute `uninstall.ps1` to perform additional
cleanup.