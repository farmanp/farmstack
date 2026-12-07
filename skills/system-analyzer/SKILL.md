---
name: system-analyzer
description: >-
  Systematically analyze any codebase, platform, or complex system using hierarchical taxonomy decomposition. Use when the user asks to understand a system, analyze architecture, explore a codebase structure, or wants a comprehensive overview of how something works. Triggers: /analyze-system, "help me understand this codebase", "analyze this system", "how does X work end-to-end"
---

# System Analyzer

Systematically decompose and understand complex systems using the 8-category taxonomy framework.

## 5-Step Analysis Process

### Step 1: Scope Definition
Before diving in, establish boundaries:
- What is the system under analysis?
- What level of depth is needed? (overview | detailed | exhaustive)
- Are there specific areas of focus?
- What output format does the user need?

### Step 2: Taxonomy Application
Apply each of the 8 categories systematically. For each category:
1. Ask "what" questions first (identify components/concepts)
2. Then ask "how" questions (understand mechanisms/flows)
3. Track coverage to ensure completeness

Load the detailed category prompts from `references/taxonomy-categories.md`.

### Step 3: Hierarchical Decomposition
For each major component discovered:
1. **Layer 1**: What is it? (identification)
2. **Layer 2**: How does it work? (mechanism)
3. **Layer 3**: Why this approach? (rationale/tradeoffs)
4. **Layer 4**: What are the implications? (dependencies, constraints)

Continue until reaching atomic/well-understood concepts.

### Step 4: Research Execution
Use available tools to gather information:
- **Codebase**: Glob, Grep, Read, LSP tools
- **Documentation**: WebFetch for external docs
- **Structure**: Directory exploration, dependency files

### Step 5: Integration & Synthesis
Compile findings into structured output:
- Executive summary
- Category-by-category breakdown
- Key insights and patterns
- Gaps and unknowns
- Recommended next steps

## Output Format

```markdown
# System Analysis: [System Name]

## Executive Summary
[2-3 paragraphs summarizing the system]

## Taxonomy Coverage

### 1. Business Domain & Use Cases
[Findings]

### 2. Core Processes/Flows
[Findings]

### 3. System Components & Architecture
[Findings]

### 4. Data and Integration
[Findings]

### 5. Technology & Infrastructure
[Findings]

### 6. Stakeholders & Roles
[Findings]

### 7. Non-Functional Requirements
[Findings]

### 8. Evolution & Dependencies
[Findings]

## Key Patterns & Insights
[Cross-cutting observations]

## Knowledge Gaps
[What couldn't be determined]

## Recommended Deep-Dives
[Areas warranting further investigation]
```

## Usage Guidelines

1. **Start broad, go deep selectively** - Cover all 8 categories at surface level first, then deep-dive based on user needs
2. **Use the Task tool with Explore agent** - For codebase exploration, spawn exploration agents
3. **Track coverage** - Reference `references/analysis-checklist.md` to ensure completeness
4. **Iterate with user** - After initial pass, ask which areas need more depth
5. **Document unknowns** - Explicitly note what couldn't be determined and why

## Example Invocations

- `/analyze-system` - Full analysis of current working directory
- `/analyze-system focus:data` - Emphasize data layer analysis
- `/analyze-system depth:overview` - High-level summary only
- "How does authentication work in this codebase?" - Triggers focused analysis
