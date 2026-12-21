# 1. PostgreSQL with pgvector as the only database

Date: 2026-12-21
Status: Accepted

## Context
The assistant needs relational data (stores, products, conversations) and vector
similarity search over product embeddings. Search must filter by store, price and
stock in the same query.

## Decision
Use PostgreSQL 18 with the pgvector extension for both. Access it through SQLModel
(built on SQLAlchemy) with synchronous sessions, and change the schema only
through Alembic migrations.

## Consequences
- One database to run, back up and explain; no separate vector database.
- Vector search and SQL filters combine in one query.
- If vector search ever outgrows Postgres, a dedicated vector store can be added
  behind the search module.
- Synchronous sessions follow FastAPI's recommended pattern; revisit if async
  database access becomes necessary.
