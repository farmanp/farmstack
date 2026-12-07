# Layer-Specific Exploration Prompts

Use these prompts when exploring each architectural layer of a codebase.

---

## 1. Presentation/UI Layer

**Goal:** Understand how users interact with the system.

### Discovery Prompts

```
Find all UI entry points and main views:
- React: Look for App.tsx, pages/, components/, routes
- Vue: Look for App.vue, views/, components/, router
- Angular: Look for app.component.ts, modules/, components/
- CLI: Look for commands/, cli.ts, main entry with arg parsing
- Web: Look for templates/, views/, static/
```

### Key Questions

1. What UI framework/library is used?
2. What are the main pages/views/screens?
3. How is routing handled?
4. What is the component hierarchy?
5. How is state managed (Redux, Context, Vuex, etc.)?
6. How do components communicate?
7. What styling approach is used?

### Files to Examine

```
# React/Vue/Angular
src/App.{tsx,vue,ts}
src/pages/
src/components/
src/routes/ or src/router/
src/store/ or src/state/

# CLI
src/cli.ts
src/commands/
src/main.ts

# Web templates
templates/
views/
```

### Documentation Output

```markdown
### Presentation Layer

**Technology:** [Framework/Library]

**Structure:**
- Entry Point: [file]
- Routing: [approach]
- State Management: [solution]

**Key Components:**
| Component | Purpose | Location |
|-----------|---------|----------|
| [Name] | [Purpose] | [Path] |

**Patterns:**
- [Pattern 1]: [Description]
- [Pattern 2]: [Description]
```

---

## 2. API/Controller Layer

**Goal:** Understand entry points and request handling.

### Discovery Prompts

```
Find all API routes and handlers:
- Express: Look for app.use, router.get/post/etc
- FastAPI: Look for @app.get, @router.post
- Go: Look for http.HandleFunc, mux.HandleFunc
- Rails: Look for routes.rb, controllers/
- Spring: Look for @RestController, @GetMapping
```

### Key Questions

1. What web framework handles HTTP?
2. How are routes defined and organized?
3. What middleware is applied?
4. How is request validation done?
5. How are responses formatted?
6. How is authentication handled at this layer?
7. What is the error handling pattern?

### Files to Examine

```
# Node/Express
src/routes/
src/controllers/
src/middleware/
src/app.ts

# Python/FastAPI/Django
app/routes/
app/views/
app/api/

# Go
handlers/
routes.go
middleware/
```

### Documentation Output

```markdown
### API Layer

**Technology:** [Framework]

**Route Organization:**
- Base Path: [path]
- Versioning: [approach]
- Authentication: [middleware/approach]

**Endpoints:**
| Method | Path | Handler | Purpose |
|--------|------|---------|---------|
| GET | /api/v1/... | handler | [Purpose] |

**Middleware Stack:**
1. [Middleware 1] - [Purpose]
2. [Middleware 2] - [Purpose]

**Error Handling:** [Approach]
```

---

## 3. Business Logic Layer

**Goal:** Understand core domain logic and services.

### Discovery Prompts

```
Find service classes and business logic:
- Look for: services/, domain/, usecases/, core/
- Classes named: *Service, *UseCase, *Interactor, *Manager
- Business rule implementations
- Domain events and handlers
```

### Key Questions

1. What are the core domain concepts/entities?
2. What services encapsulate business logic?
3. How are use cases organized?
4. What business rules are enforced?
5. How do services interact with each other?
6. What domain events exist?
7. How is transaction management handled?

### Files to Examine

```
src/services/
src/domain/
src/usecases/
src/core/
src/business/
```

### Documentation Output

```markdown
### Business Logic Layer

**Organization:** [Pattern - DDD, Use Cases, Services]

**Core Domain Concepts:**
| Concept | Description | Location |
|---------|-------------|----------|
| [Entity] | [Description] | [Path] |

**Services:**
| Service | Responsibility | Dependencies |
|---------|----------------|--------------|
| [Name] | [Purpose] | [Deps] |

**Business Rules:**
- [Rule 1]: [Description]
- [Rule 2]: [Description]

**Key Flows:**
1. [Flow name]: [Description]
```

---

## 4. Data Access Layer

**Goal:** Understand data persistence and retrieval.

### Discovery Prompts

```
Find data access patterns:
- Look for: repositories/, models/, dal/, db/
- ORM usage: Prisma, TypeORM, SQLAlchemy, GORM
- Query patterns
- Migration files
```

### Key Questions

1. What ORM/query builder is used?
2. How are repositories organized?
3. What database(s) are used?
4. How are migrations managed?
5. What is the data model?
6. How are relationships handled?
7. What caching exists?

### Files to Examine

```
src/repositories/
src/models/
src/dal/
src/db/
prisma/schema.prisma
migrations/
```

### Documentation Output

```markdown
### Data Access Layer

**Technology:** [ORM/Database]

**Data Models:**
| Model | Fields | Relationships |
|-------|--------|---------------|
| [Name] | [Key fields] | [Relations] |

**Repository Pattern:** [Yes/No, approach]

**Database:**
- Type: [SQL/NoSQL]
- Provider: [PostgreSQL, MongoDB, etc.]
- Connection: [How configured]

**Migrations:** [Tool, location]

**Caching:** [Strategy if any]
```

---

## 5. Infrastructure Layer

**Goal:** Understand external integrations and utilities.

### Discovery Prompts

```
Find infrastructure components:
- Look for: infra/, infrastructure/, external/, utils/
- External API clients
- Message queues
- File storage
- Email/notification services
```

### Key Questions

1. What external services are integrated?
2. How are external APIs called?
3. What messaging/queue system is used?
4. How is file storage handled?
5. What notification mechanisms exist?
6. How is configuration managed?
7. What observability tools are used?

### Files to Examine

```
src/infra/
src/external/
src/integrations/
src/utils/
src/config/
```

### Documentation Output

```markdown
### Infrastructure Layer

**External Integrations:**
| Service | Purpose | Client Location |
|---------|---------|-----------------|
| [Service] | [Purpose] | [Path] |

**Configuration:**
- Approach: [env vars, config files, etc.]
- Location: [path]

**Messaging:** [Queue system if any]

**Storage:** [File storage approach]

**Observability:**
- Logging: [Approach]
- Metrics: [Approach]
- Tracing: [Approach]
```

---

## Cross-Cutting Concerns

### Authentication & Authorization

```
Find auth implementation:
- Middleware for auth
- Token/session management
- Role/permission checks
- OAuth integrations
```

### Error Handling

```
Find error handling patterns:
- Global error handlers
- Custom error classes
- Error logging
- User-facing error messages
```

### Logging & Monitoring

```
Find observability:
- Logger configuration
- Log levels and formats
- Metrics collection
- Health checks
```

---

## Quick Reference: Common Patterns

| Pattern | Look For | Common Locations |
|---------|----------|------------------|
| MVC | Controllers, Models, Views | src/{controllers,models,views} |
| Clean Architecture | UseCases, Entities, Adapters | src/{usecases,domain,adapters} |
| Hexagonal | Ports, Adapters | src/{ports,adapters} |
| CQRS | Commands, Queries | src/{commands,queries} |
| Event Sourcing | Events, Aggregates | src/{events,aggregates} |
| Repository | Repositories, Entities | src/{repositories,entities} |
| Service Layer | Services | src/services |
