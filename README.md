
# GPOAI

⚙️ **GPOAI** is a modern, on-premises Group Policy management assistant, enhanced with AI capabilities for smart policy generation, auditing, and controlled deployment.

---

## 🚀 Features
- 🔐 Local-only architecture – no cloud dependencies
- 🧠 Natural language GPO generation via LLM
- 🖥️ Web dashboard with role-based access
- 📜 PowerShell-based agent for secure execution
- 🗂️ Full history & change tracking

---

## 📦 Technologies Used
- **Frontend**: React + TailwindCSS
- **Backend**: FastAPI (Python)
- **AI Engine**: Local LLMs via Ollama (e.g. Mistral, GPT4All)
- **Agent**: PowerShell scripts
- **Database**: PostgreSQL / SQLite

---

GPOAI – AI‑Assisted Group Policy Management
GPOAI is a proof‑of‑concept system that helps administrators create, manage and audit Group Policy
Objects (GPOs) using natural language prompts and an offline large language model. It is designed to
run entirely within your own infrastructure (on‑premises) with no cloud dependencies.
Features
GPO Creation from Prompt – Describe a policy in plain language (e.g. “disable USB access”) and
receive a ready‑to‑apply GPO in JSON format.
Audit Trail – Record every change to a GPO, including who performed the action and when. The
/gpo/history endpoint and history page in the UI display these records.
Version Recovery – Roll back to previous versions of GPOs from the history log (UI scaffolding
included; logic to be implemented).
Merge Tool – Compare two GPOs side‑by‑side and merge their differences, favouring changes
from the second object on conflict.
Reporting Dashboard – View and filter existing GPOs by status, scope or type. Export
functionality can be added easily.
Web Interface – A React/Next.js front‑end provides an easy‑to‑use dashboard accessible from
any modern browser.
Offline AI Engine – A lightweight wrapper around a local LLM (here mocked for demonstration)
generates policies without any Internet connection.
Project Structure
The repository is organised into separate folders for the frontend, backend, AI engine and supporting
scripts:
GPOAI/
├── backend/ # FastAPI backend implementation
│ ├── api/ # API routers (parse, merge, history, reports, auth)
│ ├── models/ # Pydantic models describing entities
│ ├── schemas/ # Request/response schemas for the API
│ ├── services/ # Business logic (AI generation, merging, reports,
auth)
│ ├── utils/ # Logging, config and token helpers
│ ├── main.py # FastAPI entrypoint
│ └── requirements.txt
├── ai_engine/ # AI generation wrapper and prompt templates
│ ├── prompts/ # Prompt templates for different policy types
│ └── ...
├── frontend/ # Next.js web interface
│ ├── pages/ # Pages: index, create GPO, history, merge, reports,
login, settings
│ ├── components/ # Reusable UI components (Navbar, Sidebar, JsonViewer,
etc.)
│ ├── context/ # React context providers for auth and GPO state
│ ├── hooks/ # Custom React hooks (authentication, data fetching,
dark mode)
│ └── utils/ # Axios instance, constants and helpers
├── agent/ # PowerShell scripts (stubs) for applying policies in
Windows
├── install/ # Installation scripts and Docker Compose example
├── database/ # Schema and seed data for the SQLite/PostgreSQL
database
└── README.md # This documentation

## Installation
## Prerequisites
Python 3.8+ – Required for the FastAPI backend.
Node.js (16+) – Required for the Next.js frontend (optional if you only need the API).
PowerShell – Required on Windows if you intend to run the agent scripts.

## 1. Clone or Extract the Repository
Unzip the project archive and navigate into the extracted GPOAI folder:
cd GPOAI

## 2. Install Backend Dependencies
Install the Python packages needed by the backend:
python -m pip install -r backend/requirements.txt
This will install FastAPI, uvicorn, httpx, pydantic and other essentials.

## 3. Run the Backend
From the project root, start the FastAPI application using uvicorn:
uvicorn backend.main:app --reload --port 8000
The API will be reachable at http://localhost:8000 . It exposes the following endpoints:
POST /gpo/parse – Convert a natural language prompt into GPO JSON.
POST /gpo/merge – Merge two GPO JSON objects.
GET /gpo/history – Retrieve the audit trail.
GET /gpo/reports – Retrieve a summary of current policies.
POST /login and POST /register – Basic authentication endpoints.

## 4. Install Frontend Dependencies (Optional)
If you wish to use the web interface, install Node dependencies and start the development server:
cd frontend
npm install
npm run dev

The UI will be available at http://localhost:3000 and communicates with the backend running on
port 8000 (configured in frontend/config/index.ts ). Pages include:
Home – Quick links to other sections.
Create GPO – Enter a prompt and see generated JSON.
History – View the audit trail.
Merge GPOs – Paste two JSON objects and merge them.
Reports – View the list of current policies.
Login/Settings – Placeholder authentication and configuration pages.

## 5. PowerShell Agent Scripts
The agent/ folder contains placeholder PowerShell scripts ( gpo_apply.ps1 , ad_utils.ps1 etc.)
that show where GPO application and logging logic would live when integrating with Windows Server
and Active Directory. These scripts are not functional in this demonstration.


# Notes
The AI engine here is mocked for demonstration; it returns predefined JSON snippets based on
keywords. To connect a real model (e.g. via Ollama) you would implement HTTP calls in
ai_engine/ollama_client.py .
Authentication is a simple in‑memory stub. For production you should store passwords hashed
in a database and issue JWT tokens.
The database folder includes a SQLite schema and seed data. You can use SQLite for testing or
configure PostgreSQL via the provided docker-compose.yml .
Contributing
Feel free to extend this skeleton by adding real database models, integrating an actual local LLM,
improving the UI and implementing full GPO application logic. Pull requests and issues are welcome!
