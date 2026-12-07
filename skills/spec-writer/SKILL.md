---
name: spec-writer
description: >-
  Write comprehensive feature specifications and PRDs using systematic taxonomy coverage. Use when the user asks to write a spec, PRD, feature document, or technical requirements. Ensures all dimensions are covered: business context, workflows, architecture, data, constraints. Triggers: /spec, "write a spec for", "create PRD", "document requirements"
---

# Spec Writer

Write comprehensive, implementation-ready specifications using the 8-category taxonomy to ensure complete coverage.

## Workflow

### Step 1: Requirements Gathering
Before writing, gather essential context:

1. **What is being built?** - Feature name and one-line description
2. **Why is it needed?** - Problem statement, user pain points
3. **Who is it for?** - Target users/personas
4. **What's the scope?** - What's in/out of scope
5. **What's the timeline/priority?** - Context for tradeoff decisions

Use `AskUserQuestion` if any of these are unclear.

### Step 2: Taxonomy-Driven Sections
Structure the spec to cover all 8 categories. Load `references/spec-template.md` for the full template.

### Step 3: Hierarchical Requirements
For each requirement, apply the what/how hierarchy:
- **What**: The capability/outcome needed
- **How**: Implementation approach (at appropriate detail level)
- **Acceptance Criteria**: Verifiable conditions for completion

### Step 4: Verification
Use `references/requirements-checklist.md` to verify completeness before delivering.

## Spec Structure Overview

```markdown
# [Feature Name] Specification

## 1. Overview
- Problem Statement
- Goals & Non-Goals
- Success Metrics

## 2. User Stories & Use Cases
- Personas involved
- User journeys
- Edge cases

## 3. Functional Requirements
- Core capabilities
- Detailed requirements with acceptance criteria
- Error handling

## 4. Technical Design
- Architecture approach
- Data model changes
- API contracts
- Integration points

## 5. Non-Functional Requirements
- Performance
- Security
- Scalability

## 6. Dependencies & Risks
- External dependencies
- Risks and mitigations
- Open questions

## 7. Implementation Plan
- Phases/milestones
- Testing strategy
- Rollout plan

## 8. Appendix
- Glossary
- References
- Revision history
```

## Writing Guidelines

### Be Specific, Not Vague
```
BAD:  "The system should be fast"
GOOD: "Search results return in <200ms for 95th percentile"
```

### Use Testable Acceptance Criteria
```
BAD:  "User can easily navigate"
GOOD: "User can reach any primary feature in ≤3 clicks from home"
```

### Separate What from How
```
WHAT: "Users can export their data in multiple formats"
HOW:  "Implement export API with format parameter; support CSV, JSON, PDF"
```

### Address Edge Cases
- What happens on error?
- What if input is empty/huge/malformed?
- What about concurrent access?
- What about partial failures?

## Usage

- `/spec` - Interactive spec creation for current context
- `/spec [feature name]` - Start spec for named feature
- "Write a spec for user authentication" - Natural language trigger

## Output

Deliver the spec in markdown format, suitable for:
- Engineering handoff
- Stakeholder review
- Future reference/documentation
