-- Database schema for GPOAI

-- Table to store users
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);

-- Table to store GPO definitions
CREATE TABLE IF NOT EXISTS gpos (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    policy JSON NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
);

-- Table to store history records
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT NOT NULL,
    action TEXT NOT NULL,
    gpo_id TEXT,
    timestamp TEXT NOT NULL
);

-- Table to store report entries (materialised view)
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gpo_id TEXT NOT NULL,
    name TEXT NOT NULL,
    status TEXT NOT NULL,
    scope TEXT
);