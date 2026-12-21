# AI Shopping Assistant

An AI-powered shopping assistant that helps customers discover products
from an online store through natural conversation.

A customer can ask questions such as:

> I'm going skiing in Lapland next week. What equipment do I need? My
> budget is €500.

The assistant searches the store's product catalogue and recommends
relevant products using real product information, prices, and
availability.

The project is designed to work with different e-commerce platforms.
Shopify, WooCommerce, and Odoo are possible integrations, but the core
shopping assistant should remain platform-independent.

## How it works

1.  A customer sends a message through an embeddable chat widget.
2.  The FastAPI backend identifies the store and loads the conversation
    context.
3.  The chat orchestrator sends the message, conversation history, and
    available tools to an LLM.
4.  The LLM decides whether it needs to search for products or retrieve
    other information.
5.  The backend executes the requested tool and searches the store's
    product catalogue.
6.  The results are returned to the LLM, which creates a
    natural-language recommendation.
7.  The backend returns the response and product information to the chat
    widget.

The LLM does not access the database directly. Backend services execute
tools, enforce permissions, and retrieve the actual store data.

## High-level architecture

```text
Customer
   |
   v
Embeddable Chat Widget
   |
   v
FastAPI Backend
   |
   v
Chat Orchestrator <----> LLM Provider
   |
   v
Backend Tools
   |
   v
Product Search Service
   |
   v
PostgreSQL + pgvector


E-commerce Platform
   |
   v
Platform Connector / Webhooks
   |
   v
Background Job Queue
   |
   v
Ingestion Worker
   |
   v
Product Catalog
   |
   v
PostgreSQL + pgvector
```

The customer chat flow uses the local product catalogue for fast
searches. Catalogue synchronization runs separately in the background,
so the customer does not have to wait for the e-commerce platform's API
during every chat request.

## Main components

- **Chat widget:** Embeddable storefront interface for customer
  conversations.
- **FastAPI backend:** API endpoints, authentication, tenant
  resolution, and request handling.
- **Chat orchestrator:** Manages LLM interactions, conversation
  context, and tool execution.
- **Product search:** Finds relevant products using keyword search,
  semantic search, and structured filters.
- **Product catalogue:** Stores normalized product information
  independently of the e-commerce platform.
- **Platform connectors:** Translate platform-specific product data
  and events into the application's internal model.
- **Background workers:** Handle catalogue imports, product updates,
  and embedding generation.
- **Database:** Stores products, embeddings, stores, and
  conversations.

## Planned technology stack

| Area | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Vector search | pgvector |
| ORM and migrations | SQLModel (built on SQLAlchemy), Alembic |
| LLM | OpenAI or another LLM provider |
| Embeddings | Embedding model provider |
| Background jobs | Redis and a worker framework |
| Testing | Pytest |
| Deployment | Docker |

The exact technologies and integrations may evolve as the project
develops.

## Architectural principles

- **Platform independence:** The core application should not depend on
  a specific e-commerce platform.
- **Multi-tenancy:** Multiple stores can use the same deployment, with
  strict isolation of each store's data.
- **Separation of responsibilities:** The LLM handles language
  understanding and tool selection; backend services enforce business
  rules and access data.
- **Asynchronous processing:** Catalogue synchronization and other
  long-running tasks happen in background workers.
- **Reliable data:** Product recommendations should be grounded in
  real catalogue data. Prices and stock should be verified when
  needed.
- **Incremental complexity:** Start with a modular monolith and
  introduce additional infrastructure only when it provides clear
  value.

## Development roadmap

1.  Build the core chat API and a working product-search tool.
2.  Add product embeddings and semantic/hybrid search.
3.  Implement conversations, authentication, and tenant isolation.
4.  Add catalogue synchronization and background processing.
5.  Build the first e-commerce platform connector.
6.  Improve reliability, observability, testing, and deployment.

## Project goal

Build a production-minded AI shopping assistant that demonstrates
practical backend and AI engineering skills, while leaving room to grow
into a product that online stores can use.
