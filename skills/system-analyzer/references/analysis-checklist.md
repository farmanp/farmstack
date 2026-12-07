# System Analysis Coverage Checklist

Use this checklist to track analysis progress and ensure comprehensive coverage.

## Pre-Analysis

- [ ] Scope defined (system boundaries clear)
- [ ] Depth level agreed (overview/detailed/exhaustive)
- [ ] Focus areas identified (if any)
- [ ] Output format confirmed

## Category Coverage

### 1. Business Domain & Use Cases
- [ ] Core problem statement identified
- [ ] Primary use cases documented (aim for 3+)
- [ ] Target users/personas understood
- [ ] Value proposition articulated
- [ ] Business entities/concepts listed

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 2. Core Processes/Flows
- [ ] Main user journeys mapped
- [ ] Primary data flows traced
- [ ] Entry points documented
- [ ] Event/trigger mechanisms identified
- [ ] Error handling patterns noted

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 3. System Components & Architecture
- [ ] Major components/modules listed
- [ ] Architectural layers identified
- [ ] Component boundaries clear
- [ ] Communication patterns documented
- [ ] Architectural style named

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 4. Data and Integration
- [ ] Core data models documented
- [ ] Storage technologies identified
- [ ] External integrations listed
- [ ] Data validation approach understood
- [ ] Caching strategy noted

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 5. Technology & Infrastructure
- [ ] Languages/frameworks identified
- [ ] Deployment model understood
- [ ] CI/CD pipeline documented
- [ ] Infrastructure requirements listed
- [ ] Dev environment setup clear

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 6. Stakeholders & Roles
- [ ] User types enumerated
- [ ] Permission model understood
- [ ] Operator interfaces documented
- [ ] Development process clear
- [ ] Code ownership identified

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 7. Non-Functional Requirements
- [ ] Performance characteristics noted
- [ ] Security model documented
- [ ] Compliance requirements identified
- [ ] Reliability mechanisms listed
- [ ] Monitoring/observability understood

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

### 8. Evolution & Dependencies
- [ ] Project history understood
- [ ] Key dependencies identified
- [ ] Technical debt noted
- [ ] Future direction captured
- [ ] Breaking change history reviewed

**Confidence:** [ ] High | [ ] Medium | [ ] Low
**Notes:** _______________

## Post-Analysis

- [ ] Executive summary written
- [ ] Cross-cutting patterns identified
- [ ] Knowledge gaps documented
- [ ] Recommended deep-dives listed
- [ ] Output reviewed with user

## Coverage Summary

| Category | Items Checked | Confidence |
|----------|---------------|------------|
| 1. Business | /5 | |
| 2. Flows | /5 | |
| 3. Architecture | /5 | |
| 4. Data | /5 | |
| 5. Technology | /5 | |
| 6. Stakeholders | /5 | |
| 7. NFRs | /5 | |
| 8. Evolution | /5 | |
| **Total** | **/40** | |

## Gap Resolution

For each low-confidence area, document:

1. **Category:**
2. **What's missing:**
3. **Why it couldn't be determined:**
4. **Suggested approach to resolve:**

---

## Quick Commands for Resolution

```bash
# Find documentation
glob "**/*.md" "**/docs/**"

# Search for concepts
grep -r "keyword" --include="*.ts" --include="*.py"

# Check dependencies
cat package.json | jq '.dependencies'
cat requirements.txt

# Review git history
git log --oneline -20
git log --all --oneline -- path/to/file
```
