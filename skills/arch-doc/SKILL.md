---
name: arch-doc
description: >-
  Generate architecture documentation by systematically exploring and documenting each layer of a codebase. Use when user asks for architecture docs, system overview, or technical documentation of existing code. Explores the codebase using layered decomposition and produces structured markdown. Triggers: /arch-doc, "document the architecture", "create system overview", "generate technical docs"
---

# Architecture Documentation Generator

Systematically explore a codebase and generate comprehensive architecture documentation using layered decomposition.

## Workflow

### Step 1: Codebase Reconnaissance
Quickly scan the codebase to understand:
- Project type (web app, CLI, library, service)
- Primary languages/frameworks
- Directory structure
- Entry points

### Step 2: Layer-by-Layer Exploration
Use the Task tool with Explore agent to investigate each architectural layer. Load `references/layer-prompts.md` for specific prompts.

**Standard Layers (top to bottom):**
1. **Presentation/UI Layer** - User interfaces, views, components
2. **API/Controller Layer** - HTTP handlers, CLI commands, entry points
3. **Business Logic Layer** - Core domain logic, services, use cases
4. **Data Access Layer** - Repositories, ORM, database queries
5. **Infrastructure Layer** - External services, utilities, configuration

### Step 3: Cross-Cutting Concerns
Document aspects that span multiple layers:
- Authentication/Authorization
- Logging/Monitoring
- Error Handling
- Configuration Management
- Dependency Injection

### Step 4: Document Generation
Compile findings into structured architecture documentation.

## Output Structure

```markdown
# [Project Name] Architecture Documentation

## Overview
- Purpose and scope
- Key technologies
- High-level architecture diagram (ASCII)

## System Context
- External dependencies
- Integration points
- Deployment environment

## Layer Architecture

### Presentation Layer
[Components, patterns, data flow]

### Application Layer
[Services, use cases, orchestration]

### Domain Layer
[Entities, business rules, domain services]

### Infrastructure Layer
[Repositories, external services, utilities]

## Key Components
[Deep-dive into critical components]

## Data Architecture
[Models, storage, data flow]

## Cross-Cutting Concerns
[Auth, logging, error handling, etc.]

## Development Guide
[How to extend, test, deploy]

## Appendix
[Glossary, diagrams, references]
```

## Exploration Strategy

### For Each Layer:

1. **Identify** - What components exist?
2. **Understand** - How do they work?
3. **Map** - How do they connect?
4. **Document** - Capture in structured format

### Tool Usage:

```
# Find entry points
Glob: "**/main.{ts,js,py,go,rs}" "**/index.{ts,js}" "**/app.{ts,js,py}"

# Find layer boundaries
Grep: "export class.*Service" "export class.*Controller" "export class.*Repository"

# Trace dependencies
Read: package.json, requirements.txt, go.mod, Cargo.toml

# Understand patterns
Read: Key files identified in each layer
```

## Output Formats

- **Full Documentation** - Complete architecture doc (default)
- **Quick Overview** - 1-2 page summary
- **Component Deep-Dive** - Focus on specific component
- **Onboarding Guide** - New developer perspective

## Usage

- `/arch-doc` - Full architecture documentation
- `/arch-doc overview` - Quick system overview
- `/arch-doc component:auth` - Deep-dive on auth component
- "Document the architecture of this project" - Natural trigger

## Quality Guidelines

1. **Be Accurate** - Verify claims by reading code
2. **Be Current** - Document what exists, not what was planned
3. **Be Useful** - Focus on what developers need to know
4. **Be Structured** - Follow consistent formatting
5. **Include Examples** - Show code snippets where helpful

## ASCII Diagram Templates

### System Context
```
                    ┌─────────────┐
                    │   Users     │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Frontend   │
                    └──────┬──────┘
                           │
┌─────────────┐     ┌──────▼──────┐     ┌─────────────┐
│ External API├────►│   Backend   ├────►│  Database   │
└─────────────┘     └─────────────┘     └─────────────┘
```

### Layer Diagram
```
┌─────────────────────────────────────────┐
│           Presentation Layer            │
│         (React, Vue, CLI, etc.)         │
├─────────────────────────────────────────┤
│            Application Layer            │
│      (Controllers, Use Cases, API)      │
├─────────────────────────────────────────┤
│             Domain Layer                │
│    (Entities, Business Rules, Logic)    │
├─────────────────────────────────────────┤
│          Infrastructure Layer           │
│    (DB, External APIs, File System)     │
└─────────────────────────────────────────┘
```
