
# DevPulse — Agent Instructions

## Project

DevPulse is an AI-assisted engineering intelligence platform for GitHub
repositories.

The long-term goal is to help engineering teams understand repository
activity, analyze pull requests, identify potential code risks, and
generate engineering insights.

The project is an early-stage open-source Ruby on Rails application.

## Product principles

- AI findings are advisory, not authoritative.
- All AI-generated findings must be reviewable by humans.
- Never present planned functionality as implemented.
- Prefer useful, focused functionality over feature count.
- Optimize for correctness, security, and maintainability.

## Architecture

- Use a modular monolith architecture.
- Follow Rails conventions unless there is a documented reason not to.
- Keep domain boundaries explicit.
- Avoid unnecessary abstractions and premature generalization.
- Do not introduce microservices, CQRS, or event sourcing without an
  approved architecture decision.
- Keep external integrations behind dedicated clients or adapters.
- Keep controllers thin.
- Put long-running and asynchronous work into background jobs.
- Enforce important invariants at the database level where possible.

## Engineering rules

- Follow Ruby and Rails conventions.
- Prefer readable, straightforward Ruby.
- Avoid unnecessary metaprogramming.
- Avoid large classes and methods with multiple responsibilities.
- Do not introduce dependencies without explaining why they are needed.
- Never silently change established architecture.
- Do not modify unrelated files.
- Do not commit secrets, credentials, or personal access tokens.

## Security

- Treat all external webhook payloads as untrusted input.
- Verify GitHub webhook signatures before processing events.
- Make webhook processing idempotent.
- Enforce organization-level data isolation.
- Never log access tokens, secrets, or sensitive payloads.
- Encrypt credentials at rest.
- Do not send secrets or sensitive repository data to AI providers.

## Testing

- Add or update tests for every behavior change.
- Cover success cases, failure cases, and relevant edge cases.
- Test authorization and tenant isolation explicitly.
- Test background job retries and idempotency where applicable.
- Do not weaken or remove tests to make an implementation pass.

## Agent workflow

Before implementing a non-trivial feature:

1. Inspect the existing code and documentation.
2. Explain the proposed implementation.
3. Identify affected modules and dependencies.
4. Identify security and data integrity implications.
5. Define the tests that will verify the behavior.

Do not implement a broad feature in one large change.
Prefer small, reviewable steps.

Ask for clarification when requirements are ambiguous or when
a decision changes the architecture.

Do not claim that a feature works unless it has been implemented
and verified.

## Documentation

- Keep README.md focused on the project overview and getting started.
- Record architecture decisions in docs/decisions/.
- Update architecture and development documentation when behavior
  or conventions change.
- Clearly distinguish implemented functionality from planned work.

## Completion criteria

Before reporting a task as complete:

- Run relevant automated tests.
- Run configured linting and static checks.
- Report commands actually executed.
- Report failures and known limitations.
- Summarize important architectural decisions.
