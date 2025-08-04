-- Seed data for GPOAI

INSERT INTO users (id, username, password) VALUES
('user-1', 'admin', 'password');

INSERT INTO gpos (id, name, description, policy, active) VALUES
('abc123', 'Disable USB', 'Disable access to removable storage', '{"policies": {"removableStorageAccess": {"deny": true}}}', 1),
('def456', 'Password Policy', 'Enforce strong passwords', '{"policies": {"passwordPolicy": {"minLength": 12, "complexity": true}}}', 0);

INSERT INTO history (user, action, gpo_id, timestamp) VALUES
('admin', 'create', 'abc123', '2025-08-04T12:00:00Z'),
('admin', 'modify', 'abc123', '2025-08-04T12:30:00Z');

INSERT INTO reports (gpo_id, name, status, scope) VALUES
('abc123', 'Disable USB', 'active', 'OU=Workstations'),
('def456', 'Password Policy', 'inactive', 'Domain');