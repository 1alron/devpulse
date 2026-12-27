# DevPulse

**AI-assisted engineering intelligence for GitHub repositories.**

DevPulse is an open-source project exploring how GitHub repository activity, pull request analysis, and AI-assisted insights can help engineering teams better understand their codebases.

The long-term goal is to build a platform that provides actionable engineering insights by combining repository data, automated analysis, and contextual AI assistance.

> **Status:** Early development. Product requirements and architecture are being defined. Application implementation has not started yet.

## Vision

Software engineering teams generate a significant amount of information through their everyday development workflows: pull requests, commits, code reviews, repository activity, and technical documentation.

However, this information is often fragmented across tools and difficult to turn into actionable insights.

DevPulse aims to make this information more accessible and useful.

The project explores several capabilities:

- AI-assisted pull request analysis.
- Repository activity insights and engineering metrics.
- Context-aware code and documentation search.
- Identification of potential code risks and technical debt.
- Periodic engineering reports and notifications.

AI-generated insights are intended to assist developers, not replace human judgment. Findings should be transparent, contextual, and reviewable.

## Planned capabilities

### GitHub integration

- Connect GitHub repositories through a GitHub App.
- Receive and process repository events through verified webhooks.
- Retrieve pull requests, commits, and code changes.

### AI-assisted analysis

- Analyze pull request changes asynchronously.
- Generate structured findings with severity and confidence levels.
- Provide contextual explanations and suggested actions.
- Track analysis history and AI usage.

### Repository intelligence

- Index source code and documentation.
- Search repository content using semantic search.
- Provide relevant code context for AI-assisted analysis.

### Engineering insights

- Track repository activity and development trends.
- Generate periodic engineering reports.
- Deliver notifications through external integrations.

## Technology

The planned technology stack includes:

- **Ruby** — primary programming language.
- **Ruby on Rails** — backend application framework.
- **PostgreSQL** — relational database and future vector search.
- **Solid Queue** — asynchronous job processing using PostgreSQL.
- **Hotwire and Stimulus** — interactive web interface.
- **Pundit** — authorization and access control.
- **RSpec** — automated testing.
- **FactoryBot** — test data generation.
- **WebMock** — external HTTP request stubbing in tests.
- **RuboCop** — Ruby linting and code style enforcement.
- **Brakeman** — static security analysis.
- **Docker** — local development and deployment.
- **GitHub Actions** — continuous integration.
- **OpenAI API** — AI-assisted analysis.
- **pgvector** — future semantic search and retrieval-augmented generation.

Technology choices may evolve as implementation requirements become clearer.

## Architecture

DevPulse is planned as a modular monolith with explicit domain boundaries.

The initial architecture will focus on:

- **Identity and Organizations** — users, organizations, memberships, and roles.
- **GitHub Integration** — GitHub App installations, API communication, and webhook processing.
- **Repositories** — connected repositories and synchronization.
- **Pull Requests** — pull request data, revisions, commits, and diffs.
- **AI Analysis** — analysis runs, findings, prompt versions, and usage tracking.
- **Knowledge Base** — source code indexing, embeddings, and semantic search.
- **Reports and Notifications** — engineering reports and external notifications.

The application will use PostgreSQL for persistent data and Solid Queue for asynchronous processing.

The architecture prioritizes maintainability, security, reliability, and incremental development over premature complexity.

## Development roadmap

1. **Product and architecture foundation** — define product requirements, domain boundaries, data model, and architecture decisions.
2. **Application foundation** — initialize Rails, configure PostgreSQL, Solid Queue, testing, development tooling, and CI.
3. **GitHub integration** — implement GitHub App installation, repository management, and webhook processing.
4. **Asynchronous processing** — implement background jobs, retries, idempotency, and rate limiting.
5. **AI-assisted analysis** — implement pull request analysis and structured findings.
6. **Repository intelligence** — introduce indexing, embeddings, semantic search, and RAG.
7. **Engineering insights** — implement reports, metrics, and notifications.
8. **Production readiness** — improve observability, security, performance, and deployment workflows.

This roadmap is directional and does not represent a delivery commitment. Features will be marked as implemented only after they are developed and verified.

## Project principles

- Human oversight over AI-generated findings.
- Security and privacy by design.
- Explicit domain boundaries.
- Reliable asynchronous processing.
- Testable and maintainable code.
- Incremental delivery.
- Transparency about implemented and planned functionality.

## Contributing

The project is currently in its early development stage.

Architecture and development guidelines will be documented in `AGENTS.md` and the `docs/` directory as the project evolves.

Contributions and feedback are welcome as the project matures.

## License

No license has been selected yet.

Until a license is added, all rights are reserved by the copyright holder.