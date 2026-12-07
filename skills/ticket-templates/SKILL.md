---
name: ticket-templates
description: >-
  Provides AI-ready ticket templates for creating stories, bugs, infra, and spike tickets
---

# Ticket Templates Skill

Use these AI-ready ticket templates when creating tickets for any project.

## Available Templates

### Story Template
For feature work and user stories.

```markdown
# AI-Ready Story Template (Core)

## 1. Intent (Required)
**User Story:**
As a [user or system]
I want [capability]
So that [value]

**Success Looks Like:**
[One sentence describing the desired end state]

## 2. Context & Constraints (Required)
**Background:**
[Why this is needed]

**Scope:**
- **In Scope:** [What we are doing]
- **Out of Scope:** [What we are NOT doing]

**Constraints:**
- [Tech / Legal / UX / Performance]

## 3. Acceptance Criteria (Required)
*Format: Gherkin (Given/When/Then)*

**Scenario: [Behavior Name]**
Given [initial state]
And [preconditions]
When [action or event]
Then [expected outcome]
And [side effects]

## 4. AI Execution Instructions (Required)
**Allowed to Change:**
- [UI / API / DB / Config]

**Must NOT Change:**
- [Public Contracts / Data Models / Existing Behavior]

**Ambiguity Rule:**
If unclear, acceptance criteria override all other sections.

## 5. Planned Git Commit Message(s) (Required)
*Format: Conventional Commits (<type>(<scope>): <subject>)*
*Example: feat(auth): allow users to reset password via email*

- [commit 1]

## 6. Verification & Definition of Done (Required)
- [ ] Acceptance criteria pass
- [ ] Tests written and passing
- [ ] Code reviewed
- [ ] No breaking changes

## 7. Resources
- [Link to Design]
- [Link to Docs]
```

### Bug Template
For bug fixes.

```markdown
# AI-Ready Bug Template

## 1. Bug Summary (Required)
**Title:** [Short descriptive title]

**Severity:** [Critical / High / Medium / Low]

**Observed Behavior:**
[What is happening]

**Expected Behavior:**
[What should happen]

## 2. Reproduction Steps (Required)
1. [Step 1]
2. [Step 2]
3. [Step 3]

**Environment:**
- OS: [e.g., iOS 17, macOS 14]
- App Version: [e.g., 1.0.0]
- Device: [e.g., iPhone 15, Simulator]

## 3. Root Cause Analysis
**Hypothesis:**
[What you think is causing it]

**Affected Files:**
- [file1.ts]
- [file2.tsx]

## 4. Fix Requirements (Required)
**Acceptance Criteria:**
- [ ] Bug no longer reproduces
- [ ] No regression in related functionality
- [ ] Tests added to prevent recurrence

## 5. Planned Git Commit Message(s)
- fix([scope]): [description]

## 6. Verification
- [ ] Bug verified fixed
- [ ] Tests pass
- [ ] No regressions
```

### Infra Template
For infrastructure and refactoring work.

```markdown
# AI-Ready Infra Template

## 1. Objective (Required)
**What:**
[What infrastructure/refactoring work needs to be done]

**Why:**
[Why this is needed - performance, maintainability, security, etc.]

## 2. Scope (Required)
**In Scope:**
- [System/component to change]

**Out of Scope:**
- [What we are NOT touching]

## 3. Technical Approach
**Strategy:**
[High-level approach]

**Files to Modify:**
- [file1]
- [file2]

**Dependencies:**
- [New packages needed]
- [Services to configure]

## 4. Acceptance Criteria (Required)
- [ ] [Criteria 1]
- [ ] [Criteria 2]
- [ ] No breaking changes to existing functionality

## 5. Rollback Plan
[How to revert if something goes wrong]

## 6. Planned Git Commit Message(s)
- chore([scope]): [description]
- refactor([scope]): [description]

## 7. Verification
- [ ] Acceptance criteria pass
- [ ] Tests pass
- [ ] Performance validated (if applicable)
```

### Spike Template
For research and investigation tasks.

```markdown
# AI-Ready Spike Template

## 1. Research Question (Required)
**Question:**
[What are we trying to learn or decide?]

**Context:**
[Why do we need to know this?]

## 2. Scope & Timebox
**Timebox:** [e.g., 2 hours, 1 day]

**In Scope:**
- [What to investigate]

**Out of Scope:**
- [What NOT to investigate]

## 3. Success Criteria (Required)
**Deliverables:**
- [ ] Written summary of findings
- [ ] Recommendation with pros/cons
- [ ] Next steps identified

## 4. Research Plan
1. [Research step 1]
2. [Research step 2]
3. [Document findings]

## 5. Findings
[To be filled after research]

**Options Considered:**
| Option | Pros | Cons |
|--------|------|------|
| A | | |
| B | | |

**Recommendation:**
[Your recommendation and reasoning]

## 6. Next Steps
- [ ] [Action item 1]
- [ ] [Action item 2]
```

## Usage

When asked to create a ticket, use the appropriate template above. Fill in all required sections and remove placeholder text.

### Naming Convention
Use the format: `[TYPE]-[NUMBER]-[slug].md`
- `FEAT-001-user-authentication.md`
- `BUG-002-login-crash.md`
- `INFRA-003-database-migration.md`
- `SPIKE-004-caching-strategy.md`
