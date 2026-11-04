import { DatabaseSync } from 'node:sqlite';
import { mkdirSync } from 'node:fs';
import { dirname } from 'node:path';

export function createStore(filename) {
  if (filename !== ':memory:') mkdirSync(dirname(filename), { recursive: true });
  const db = new DatabaseSync(filename);
  db.exec(`PRAGMA journal_mode = WAL; PRAGMA busy_timeout = 5000;
    CREATE TABLE IF NOT EXISTS activity (
      contact_id TEXT PRIMARY KEY,
      status TEXT NOT NULL DEFAULT 'not_started',
      pinned INTEGER NOT NULL DEFAULT 0,
      notes TEXT NOT NULL DEFAULT '',
      next_call TEXT NOT NULL DEFAULT '',
      updated_at TEXT NOT NULL,
      updated_by TEXT NOT NULL,
      version INTEGER NOT NULL DEFAULT 1
    );`);
  const convert = row => ({ contactId: row.contact_id, status: row.status, pinned: Boolean(row.pinned),
    notes: row.notes, nextCall: row.next_call, updatedAt: row.updated_at, updatedBy: row.updated_by, version: row.version });
  const select = db.prepare('SELECT * FROM activity WHERE contact_id = ?');
  return {
    all() { return Object.fromEntries(db.prepare('SELECT * FROM activity').all().map(row => [row.contact_id, convert(row)])); },
    save(id, value, actor) {
      db.exec('BEGIN IMMEDIATE');
      try {
        const old = select.get(id);
        const version = old?.version || 0;
        if (value.version !== version) {
          const error = new Error('This contact was updated elsewhere. Reload its notes before saving.');
          error.status = 409;
          throw error;
        }
        const timestamp = new Date().toISOString();
        db.prepare(`INSERT INTO activity (contact_id,status,pinned,notes,next_call,updated_at,updated_by,version)
          VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(contact_id) DO UPDATE SET
          status=excluded.status,pinned=excluded.pinned,notes=excluded.notes,next_call=excluded.next_call,
          updated_at=excluded.updated_at,updated_by=excluded.updated_by,version=excluded.version`)
          .run(id, value.status, Number(value.pinned), value.notes, value.nextCall, timestamp, actor, version+1);
        const result = convert(select.get(id));
        db.exec('COMMIT');
        return result;
      } catch (error) {
        db.exec('ROLLBACK');
        throw error;
      }
    },
    close() { db.close(); },
  };
}
