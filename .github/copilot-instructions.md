# Copilot Instructions for taskdun-backend

## Overview
- This is a backend project located in `c:\projetos\taskdun-backend`.
- The codebase is organized by feature modules under `src/`, with clear separation between controllers, services, repositories, and models.
- Follows a layered architecture: API routes/controllers → services → repositories → database/models.

## Key Patterns & Conventions
- Use dependency injection for services and repositories (see `src/container.ts`).
- Controllers handle HTTP logic and delegate business logic to services (see `src/controllers/TaskController.ts`).
- Services encapsulate business logic and interact with repositories (see `src/services/TaskService.ts`).
- Repositories abstract database access (see `src/repositories/TaskRepository.ts`).
- Data models are defined in `src/models/` (e.g., `Task.ts`).
- Use DTOs for request/response validation (see `src/dtos/`).
- Error handling uses custom error classes in `src/errors/`.
- Project uses TypeScript throughout; follow existing type definitions and interfaces.

## Developer Workflows
- Build: `npm run build` (outputs to `dist/`)
- Start (dev): `npm run dev` (uses nodemon)
- Start (prod): `npm start`
- Test: `npm test` (Jest, see `jest.config.js`)
- Lint: `npm run lint` (ESLint)
- Environment variables are managed via `.env` (see `.env.example` for required keys).

## Integration Points
- Database: Uses PostgreSQL via TypeORM (see `ormconfig.js`).
- External APIs: Integrations are in `src/integrations/`.
- Authentication: JWT-based, middleware in `src/middleware/auth.ts`.
- API docs: Swagger at `/docs` (see `src/swagger.ts`).

## Project-Specific Notes
- All new endpoints must be documented in Swagger.
- Use the `ApiError` class for consistent error responses.
- Prefer async/await; avoid callbacks and raw promises.
- Follow the naming conventions in `src/` (e.g., `TaskService`, `TaskRepository`).
- Place integration tests in `tests/integration/` and unit tests in `tests/unit/`.

## Examples
- See `src/controllers/TaskController.ts` for controller patterns.
- See `src/services/TaskService.ts` for service logic.
- See `src/repositories/TaskRepository.ts` for repository abstraction.

---

If you are unsure about a pattern or workflow, reference the files above or ask for clarification.
