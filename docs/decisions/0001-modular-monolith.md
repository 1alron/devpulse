# ADR 0001: Use a Modular Monolith Architecture

- **Status:** Accepted
- **Date:** 2026-12-27

## Context

DevPulse is an early-stage application designed to provide AI-assisted engineering intelligence for GitHub repositories.

The platform is expected to integrate with external services, process GitHub events, analyze pull requests asynchronously, store engineering insights, and provide reports to engineering teams.

The system will initially be developed and maintained by a small development effort.

The architecture must support:

- Clear separation of business responsibilities.
- Maintainable and testable code.
- Reliable asynchronous processing.
- Secure handling of GitHub integrations and repository data.
- Future growth without introducing unnecessary infrastructure complexity.

Several architectural approaches were considered, including a monolithic application and a microservices architecture.

## Decision

DevPulse will use a **Modular Monolith** architecture built with Ruby on Rails.

The application will be deployed as a single application with clearly defined internal domain boundaries.

The initial domain areas are:

- Identity and Organizations
- GitHub Integration
- Repositories
- Pull Requests
- AI Analysis
- Knowledge Base
- Reports and Notifications

Each domain area should have clearly defined responsibilities and interfaces.

Modules must not depend on each other's internal implementation details. Cross-module interactions should happen through explicit service interfaces or other well-defined application boundaries.

The application will initially use:

- Ruby on Rails as the application framework.
- PostgreSQL as the primary relational database.
- Solid Queue for asynchronous job processing.

## Consequences

### Positive

- Simpler development and deployment compared to microservices.
- Easier local development and debugging.
- Shared database transactions where appropriate.
- Clearer separation of business responsibilities.
- Ability to evolve individual domain areas without immediately introducing distributed infrastructure.

### Negative

- Domain boundaries must be maintained through development discipline.
- A single application deployment means modules share the same runtime environment.
- Poorly designed dependencies could lead to a tightly coupled monolith.
- Some components may eventually require independent scaling.

## Constraints

- Do not introduce microservices without a documented architectural justification.
- Do not introduce CQRS or Event Sourcing without a specific business or technical requirement.
- Avoid premature abstractions and unnecessary infrastructure.
- Keep module responsibilities explicit.
- Prefer simple, testable solutions that follow established Rails conventions.

## Future Considerations

The architecture may evolve if specific domains develop independent scaling, deployment, or reliability requirements.

Any significant architectural change should be documented in a new ADR.