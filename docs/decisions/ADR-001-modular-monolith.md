
# ADR-001: Adopt Modular Monolith Architecture

## Status

Accepted

## Context

ApplyFlow requires a maintainable, scalable and testable
backend for managing internship applications, user accounts,
status history and automated reminders.

A microservices architecture would introduce unnecessary
operational complexity during the initial development phase.

## Decision

ApplyFlow will use a modular monolith architecture with
a separate background worker for asynchronous tasks.

The backend will use:

- FastAPI for REST APIs
- PostgreSQL for persistent data
- SQLAlchemy for database access
- Alembic for database migrations
- Redis for background job coordination
- Pytest for automated testing
- GitHub Actions for continuous integration

Business functionality will be separated into logical modules
with clearly defined responsibilities.

## Alternatives Considered

### Traditional Monolith

Simple to develop but may become difficult to maintain
without clear module boundaries.

### Microservices

Provides independent deployment and scaling but introduces
distributed system complexity and operational overhead.

## Consequences

### Positive

- Simpler deployment
- Easier debugging and testing
- Clear separation of responsibilities
- Lower infrastructure complexity
- Easier future architectural evolution

### Negative

- API modules share a deployment lifecycle
- Module boundaries require development discipline
- Independent module scaling is limited

## Future Considerations

Individual modules may be extracted into independent
services if measured scalability or operational
requirements justify the change.
