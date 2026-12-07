# Taxonomy Categories for System Analysis

The 8-category framework for comprehensive system understanding.

---

## 1. Business Domain & Use Cases

**Purpose:** Understand the problem space and value proposition.

### What Questions
- What problem does this system solve?
- What are the primary use cases?
- Who are the target users/customers?
- What value does it deliver?
- What are the key business entities/concepts?

### How Questions
- How do users interact with the system?
- How does it fit into the larger business context?
- How is success measured?
- How do different use cases relate to each other?

### Exploration Prompts
```
- Find README, docs/, or documentation folders
- Look for user stories, requirements, or spec files
- Examine UI/frontend for user-facing features
- Search for "user", "customer", "feature" in code comments
```

### Completeness Criteria
- [ ] Core problem statement identified
- [ ] 3+ primary use cases documented
- [ ] Target user personas understood
- [ ] Value proposition clear

---

## 2. Core Processes/Flows

**Purpose:** Map the main workflows and data flows through the system.

### What Questions
- What are the main user journeys/workflows?
- What are the key data flows?
- What are the critical paths?
- What events/triggers drive system behavior?

### How Questions
- How does data flow from input to output?
- How do different workflows interact?
- How are errors/exceptions handled in flows?
- How are long-running processes managed?

### Exploration Prompts
```
- Trace entry points (API routes, UI handlers, CLI commands)
- Follow controller/handler logic to services
- Map pub/sub, event, or message patterns
- Identify background jobs/workers
```

### Completeness Criteria
- [ ] Primary user flows mapped
- [ ] Data flow from ingestion to output traced
- [ ] Event/trigger mechanisms identified
- [ ] Error handling patterns documented

---

## 3. System Components & Architecture

**Purpose:** Understand the structural organization and module boundaries.

### What Questions
- What are the main components/modules/services?
- What are the architectural layers?
- What are the system boundaries?
- What patterns are used (MVC, hexagonal, microservices)?

### How Questions
- How do components communicate?
- How are dependencies managed?
- How is the codebase organized?
- How are cross-cutting concerns handled?

### Exploration Prompts
```
- Examine directory structure (src/, packages/, services/)
- Look for DI containers, module definitions
- Find interface definitions between layers
- Identify shared libraries/utilities
```

### Completeness Criteria
- [ ] Major components identified and named
- [ ] Layer boundaries clear
- [ ] Component communication patterns documented
- [ ] Architectural style identified

---

## 4. Data and Integration

**Purpose:** Understand data models, storage, and external integrations.

### What Questions
- What are the core data models/entities?
- What databases/storage systems are used?
- What external APIs/services are integrated?
- What data formats are used (JSON, protobuf, etc.)?

### How Questions
- How is data validated and transformed?
- How are database migrations handled?
- How do integrations handle failures?
- How is data consistency maintained?

### Exploration Prompts
```
- Find schema files, migrations, ORM models
- Look for API clients, SDK integrations
- Examine serialization/deserialization logic
- Check for caching layers
```

### Completeness Criteria
- [ ] Core entities/models documented
- [ ] Storage technologies identified
- [ ] External integrations listed
- [ ] Data flow between systems mapped

---

## 5. Technology & Infrastructure

**Purpose:** Understand the tech stack, deployment, and operational environment.

### What Questions
- What languages/frameworks are used?
- What infrastructure is required?
- What CI/CD pipelines exist?
- What monitoring/observability tools are used?

### How Questions
- How is the application deployed?
- How does it scale?
- How are secrets/configuration managed?
- How is the development environment set up?

### Exploration Prompts
```
- Check package.json, Cargo.toml, requirements.txt, go.mod
- Find Dockerfile, docker-compose, k8s manifests
- Look for CI configs (.github/workflows/, .gitlab-ci.yml)
- Examine environment files and config management
```

### Completeness Criteria
- [ ] Primary languages/frameworks identified
- [ ] Deployment model understood
- [ ] Infrastructure dependencies documented
- [ ] Dev environment reproducible

---

## 6. Stakeholders & Roles

**Purpose:** Understand who operates, uses, and maintains the system.

### What Questions
- Who are the end users?
- Who operates/maintains the system?
- Who are the developers/contributors?
- What roles/permissions exist in the system?

### How Questions
- How are different user types authenticated?
- How are permissions/access controlled?
- How do operators interact with the system?
- How is the codebase governed (PR process, ownership)?

### Exploration Prompts
```
- Find auth/authorization code
- Look for role definitions, permission models
- Check CODEOWNERS, CONTRIBUTING.md
- Examine admin/operator interfaces
```

### Completeness Criteria
- [ ] User types/personas identified
- [ ] Permission model understood
- [ ] Operational interfaces documented
- [ ] Development governance clear

---

## 7. Non-Functional Requirements

**Purpose:** Understand quality attributes and constraints.

### What Questions
- What are the performance requirements/SLAs?
- What security measures are in place?
- What compliance requirements exist?
- What are the reliability/availability targets?

### How Questions
- How is performance measured and optimized?
- How is security enforced?
- How is compliance validated?
- How are failures detected and recovered?

### Exploration Prompts
```
- Find rate limiting, caching, optimization code
- Look for security middleware, auth checks
- Check for audit logging, compliance features
- Examine health checks, circuit breakers
```

### Completeness Criteria
- [ ] Performance characteristics understood
- [ ] Security model documented
- [ ] Compliance requirements identified
- [ ] Reliability mechanisms documented

---

## 8. Evolution & Dependencies

**Purpose:** Understand history, external dependencies, and future direction.

### What Questions
- What is the project history/evolution?
- What external dependencies exist?
- What technical debt is known?
- What is the roadmap/future direction?

### How Questions
- How has the architecture evolved?
- How are dependencies managed/updated?
- How is technical debt tracked?
- How are breaking changes handled?

### Exploration Prompts
```
- Read CHANGELOG, release notes
- Examine git history for major changes
- Check dependency files for versions
- Look for TODO, FIXME, tech debt tracking
```

### Completeness Criteria
- [ ] Major version history understood
- [ ] Key dependencies identified
- [ ] Known technical debt documented
- [ ] Future direction captured (if available)

---

## Quick Reference Matrix

| Category | What | How | Key Files |
|----------|------|-----|-----------|
| 1. Business | Problems, users, value | User journeys | README, docs/ |
| 2. Flows | Workflows, data paths | Event handling | routes/, handlers/ |
| 3. Architecture | Components, layers | Communication | src/, packages/ |
| 4. Data | Models, storage | Validation, sync | models/, migrations/ |
| 5. Technology | Stack, infra | Deploy, scale | package.json, Dockerfile |
| 6. Stakeholders | Users, operators | Auth, permissions | auth/, roles/ |
| 7. NFRs | SLAs, security | Enforcement | middleware/, security/ |
| 8. Evolution | History, deps | Updates, debt | CHANGELOG, deps |
