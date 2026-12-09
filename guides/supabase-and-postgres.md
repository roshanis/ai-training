# Supabase and Postgres Tips

Practical notes for connecting Python and Streamlit to hosted Postgres on Supabase (Weeks 5 to 8).

---

## 1. Use the Session Pooler connection string

Supabase offers a **Direct connection** (IPv6-only on free projects) and a **Session pooler** connection (IPv4 + IPv6).

- Many home broadband connections in India — and **Streamlit Community Cloud** — cannot reach Supabase's IPv6-only direct address.
- **Always use the Session pooler URI** (port `5432`, host ending in `.pooler.supabase.com`) from Supabase's **Connect** dialog.
- **Important username format:** Through the pooler, the username is **`<role_name>.<project_ref>`** — not just `<role_name>`. For example, if your project ref is `abcdefghijkl` and your custom role is `app_reader`, the username is:
  ```text
  app_reader.abcdefghijkl
  ```

---

## 2. Install `psycopg[binary]`

Use `psycopg` (version 3) with the `[binary]` extra so you do not need to install Postgres or `libpq` locally on your Mac or on Streamlit Community Cloud:

```sh
pip install "psycopg[binary]"
```

And in `requirements.txt`, write:

```text
psycopg[binary]
```

*(Note the quotes in Terminal: macOS `zsh` treats unquoted `[binary]` as a filename wildcard.)*

---

## 3. Loading `Chinook_PostgreSql.sql` into Supabase (Week 6)

1. Download `Chinook_PostgreSql.sql` from [lerocha/chinook-database](https://github.com/lerocha/chinook-database).
2. Remove the first few lines that run `DROP DATABASE`, `CREATE DATABASE`, and `\c chinook` — Supabase's SQL Editor connects to the existing `postgres` database and rejects `\c`.
3. Paste the rest into the Supabase SQL Editor and run it.
   - If the browser SQL Editor feels slow or times out on the large `INSERT` section, you can split the file in two (table creation first, then `INSERT`s) or run it from Python using `psycopg` with your admin connection string.
4. Notice table names in the Postgres version are lowercase with underscores (`invoice_line`, not `InvoiceLine`). Verify your test sheet queries against Postgres.

---

## 4. The two-role security pattern (Week 7)

Never let an LLM's SQL run as the `postgres` admin user — and do **not** mix `default_transaction_read_only = on` with `INSERT` logging on the same role, because PostgreSQL will reject `INSERT INTO query_logs` inside a read-only transaction.

Instead, split permissions across **two dedicated least-privilege roles**:

### Role 1: `app_reader` — used ONLY by `run_sql()` for model-generated SQL

```sql
CREATE ROLE app_reader LOGIN PASSWORD 'choose-a-strong-password-1';

REVOKE ALL ON SCHEMA public FROM app_reader;
GRANT USAGE ON SCHEMA public TO app_reader;

-- Grant SELECT only on the Chinook tables (never on query_logs!)
GRANT SELECT ON
  album, artist, customer, employee, genre,
  invoice, invoice_line, media_type, playlist, playlist_track, track
TO app_reader;

-- Defense in depth: force read-only transactions and cap slow queries
ALTER ROLE app_reader SET default_transaction_read_only = on;
ALTER ROLE app_reader SET statement_timeout = '5s';
```

### Role 2: `app_logger` — used ONLY by your app's own logging code

```sql
CREATE TABLE IF NOT EXISTS query_logs (
  id BIGSERIAL PRIMARY KEY,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  question TEXT NOT NULL,
  steps INT,
  sql_queries TEXT,
  input_tokens INT,
  output_tokens INT,
  cost_inr NUMERIC(10, 4),
  duration_sec NUMERIC(10, 2)
);

CREATE ROLE app_logger LOGIN PASSWORD 'choose-a-strong-password-2';

REVOKE ALL ON SCHEMA public FROM app_logger;
GRANT USAGE ON SCHEMA public TO app_logger;
GRANT INSERT ON TABLE query_logs TO app_logger;
GRANT USAGE, SELECT ON SEQUENCE query_logs_id_seq TO app_logger;
```

*(If you also want a global daily question cap in the app, either grant `SELECT (id, created_at)` on `query_logs` to `app_logger` so it can run `SELECT COUNT(*) FROM query_logs WHERE created_at > NOW() - INTERVAL '1 day'`, or check the count with a small `SECURITY DEFINER` function — keeping `app_reader` completely unable to see `query_logs`.)*

### Verify the guardrails

Connect as `app_reader.<project_ref>` and confirm that **all** of these fail at the database level:

- `DELETE FROM invoice WHERE invoice_id = 1;` → permission denied / read-only transaction
- `WITH x AS (DELETE FROM invoice WHERE invoice_id = 1 RETURNING *) SELECT * FROM x;` → blocked by the role, even though it contains `SELECT`
- `SELECT * FROM query_logs;` → permission denied for table `query_logs`

---

## 5. Free-tier sleep and pause limits

- **Streamlit Community Cloud:** Free apps sleep after ~12 hours with no visitors (they wake up when someone opens the link and clicks the wake button).
- **Supabase:** Free projects pause after 7 days of inactivity. Restore the project from the Supabase dashboard the day before any demo or interview.

Back to: [Guides index](README.md) · [Course home](../README.md)
