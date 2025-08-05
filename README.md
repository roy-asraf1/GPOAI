
# GPOAI

⚙️ **GPOAI** is a modern, on-premises Group Policy management assistant, enhanced with AI capabilities for smart policy generation, auditing, and controlled deployment.
**GPOAI** is a proof-of-concept system for managing Group Policy Objects (GPOs) using natural language commands and a local AI engine – with no cloud dependency.

> ✅ Fully On-Premises  
> 🛑 No Internet Required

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
## 🚀 Features

- **📝 GPO Creation from Prompt**  
  Describe a policy in plain language (e.g., _“disable USB access”_) and receive a ready-to-apply GPO in JSON format.

- **📜 Audit Trail**  
  Every change to a GPO is logged with user and timestamp.  
  Accessible via `/gpo/history` and the **History** UI page.

- **♻️ Version Recovery**  
  Roll back to previous versions of GPOs using the version history.  
  *(UI is ready; backend logic to be implemented)*

- **🧬 Merge Tool**  
  Compare two GPO JSONs side-by-side and merge their differences.  
  Conflicts favor changes from the second object.

- **📊 Reporting Dashboard**  
  View and filter GPOs by type, scope, and status.  
  *(Export functionality is easy to add)*

- **🌐 Web Interface**  
  Built with **React** and **Next.js**, accessible via any modern browser.

- **🧠 Offline AI Engine**  
  A lightweight mock LLM that runs locally with no Internet required.  
  Replaceable with real models like [Ollama](https://ollama.ai).

---


## ⚙️ Installation Guide

### 📋 Prerequisites

- **Python 3.8+** – Required for running the FastAPI backend  
- **Node.js 16+** – Required for running the React frontend *(optional)*  
- **PowerShell** – Required for agent scripts used with Active Directory

---

### 2️⃣ Install Backend Dependencies

```bash
python -m pip install -r backend/requirements.txt
```

This will install the necessary packages, including:  
- FastAPI  
- Uvicorn  
- HTTPX  
- Pydantic

---

### 3️⃣ Run the Backend Server

```bash
uvicorn backend.main:app --reload --port 8000
```

📍 The API will be available at: `http://localhost:8000`

#### Available Endpoints:

| Method | Path            | Description                                  |
|--------|------------------|----------------------------------------------|
| POST   | `/gpo/parse`     | Convert a natural prompt into GPO JSON       |
| POST   | `/gpo/merge`     | Merge two GPO JSON objects                   |
| GET    | `/gpo/history`   | View change history (Audit Trail)            |
| GET    | `/gpo/reports`   | View a summary of current GPOs               |
| POST   | `/login`         | User login *(stub only)*                     |
| POST   | `/register`      | User registration *(stub only)*              |

---

### 4️⃣ (Optional) Run the Frontend Interface

```bash
cd frontend
npm install
npm run dev
```

🌐 The interface will be available at: `http://localhost:3000`  
(Communicates with backend on port 8000 – configured in `frontend/config/index.ts`)

#### UI Pages:

- **Home** – Navigation dashboard  
- **Create GPO** – Input natural prompt and generate JSON  
- **History** – View GPO changes  
- **Merge GPOs** – Compare and merge two JSON files  
- **Reports** – View current GPO list  
- **Login / Settings** – Basic UI for demo purposes

---

### 5️⃣ PowerShell Agent Scripts (Demo Only)

The `agent/` folder includes demo scripts like:

- `gpo_apply.ps1`  
- `ad_utils.ps1`

These represent where you'd apply GPOs and interact with Active Directory.

---

### 🧪 Notes for Development

- 🤖 AI engine is currently mocked – you can connect a real engine (e.g., Ollama) by modifying `ai_engine/ollama_client.py`
- 🔐 Authentication is basic and in-memory – use hashed passwords and JWTs for production
- 🗃️ Database:  
  - SQLite schema and test data are provided in `database/`  
  - PostgreSQL can be used via `docker-compose.yml`

---

### 🧱 Project Structure

```bash
GPOAI/
├── backend/                # FastAPI backend
│   └── main.py             # API entry point
├── frontend/               # React + Next.js UI
├── agent/                  # PowerShell scripts (demo only)
├── ai_engine/              # NLP integration layer
├── database/               # DB schema and sample data
├── docker-compose.yml      # PostgreSQL setup (optional)
└── README.md
```
