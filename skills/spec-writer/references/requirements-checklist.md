# Spec Completeness Checklist

Use this checklist to verify the specification is complete and ready for review.

---

## Section Completeness

### 1. Overview
- [ ] Problem statement clearly articulates the pain point
- [ ] Goals are specific and measurable
- [ ] Non-goals explicitly state what's out of scope
- [ ] Success metrics have baselines and targets

### 2. User Stories & Use Cases
- [ ] All relevant personas identified
- [ ] User stories follow "As a... I want... So that..." format
- [ ] Each story has testable acceptance criteria
- [ ] Primary user flows documented
- [ ] Edge cases and error scenarios covered

### 3. Functional Requirements
- [ ] Requirements are numbered and prioritized
- [ ] Each requirement has clear acceptance criteria
- [ ] Input/output specifications defined
- [ ] Error handling explicitly stated
- [ ] No ambiguous terms ("fast", "easy", "good")

### 4. Technical Design
- [ ] Architecture approach explained
- [ ] Data model changes documented
- [ ] API contracts specified
- [ ] Integration points identified
- [ ] State management addressed

### 5. Non-Functional Requirements
- [ ] Performance targets specified with numbers
- [ ] Security requirements enumerated
- [ ] Scalability approach defined
- [ ] Reliability targets set
- [ ] Compliance requirements identified

### 6. Dependencies & Risks
- [ ] All dependencies listed with owners
- [ ] Risks identified with mitigations
- [ ] Open questions tracked with owners
- [ ] Blocking dependencies flagged

### 7. Implementation Plan
- [ ] Phases defined with deliverables
- [ ] Testing strategy covers all levels
- [ ] Rollout plan includes stages
- [ ] Rollback plan exists
- [ ] Monitoring/alerting defined

### 8. Appendix
- [ ] Domain terms defined in glossary
- [ ] References linked
- [ ] Revision history started

---

## Taxonomy Coverage Verification

Cross-check against the 8-category framework:

| Category | Coverage | Section(s) |
|----------|----------|------------|
| 1. Business Domain | [ ] | Overview, User Stories |
| 2. Core Flows | [ ] | User Flows, Functional Reqs |
| 3. Architecture | [ ] | Technical Design |
| 4. Data/Integration | [ ] | Data Model, API, Integrations |
| 5. Technology | [ ] | Technical Design |
| 6. Stakeholders | [ ] | Personas, Roles |
| 7. NFRs | [ ] | Non-Functional Requirements |
| 8. Evolution | [ ] | Dependencies, Phases |

---

## Quality Checks

### Clarity
- [ ] No undefined acronyms or jargon
- [ ] Technical terms in glossary
- [ ] Diagrams where helpful
- [ ] Examples for complex concepts

### Consistency
- [ ] Terminology used consistently
- [ ] Formatting follows template
- [ ] All sections use same detail level
- [ ] Cross-references are accurate

### Testability
- [ ] Every requirement has acceptance criteria
- [ ] Acceptance criteria are binary (pass/fail)
- [ ] No subjective criteria ("user-friendly")
- [ ] Edge cases have expected behaviors

### Completeness
- [ ] All user questions answered
- [ ] No TBDs or TODOs in final draft
- [ ] Open questions have owners and dates
- [ ] Dependencies are all identified

### Feasibility
- [ ] Technical approach is realistic
- [ ] Dependencies are achievable
- [ ] Timeline aligns with complexity
- [ ] Resources/skills available

---

## Common Issues to Check

### Scope Creep Signals
- [ ] No features added beyond original ask
- [ ] Non-goals haven't become goals
- [ ] "Nice to have" clearly separated from "must have"

### Missing Error Handling
- [ ] What if user input is invalid?
- [ ] What if external service is down?
- [ ] What if data is missing/corrupt?
- [ ] What if operation times out?
- [ ] What if concurrent access conflicts?

### Security Gaps
- [ ] Authentication requirements clear
- [ ] Authorization for each operation defined
- [ ] Sensitive data handling specified
- [ ] Input validation requirements listed
- [ ] Audit requirements identified

### Performance Gaps
- [ ] Response time targets set
- [ ] Throughput requirements defined
- [ ] Data volume considerations
- [ ] Caching strategy if needed
- [ ] Background processing for heavy operations

---

## Pre-Submission Checklist

Before sharing for review:

- [ ] Spell-checked
- [ ] Links all work
- [ ] Diagrams render correctly
- [ ] Version number updated
- [ ] Date updated
- [ ] Author listed
- [ ] Reviewers identified

---

## Review Facilitation

Suggested review questions:

1. "Is the problem statement accurate and complete?"
2. "Are any use cases missing?"
3. "Is the technical approach feasible?"
4. "Are there dependencies we haven't identified?"
5. "What could go wrong that we haven't considered?"
6. "Is the scope appropriate for the timeline?"
