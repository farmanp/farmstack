For ordinary sessions follow [the conversation workflow](conversation.md). The directory tree below illustrates responsibilities. Use existing project records and host capabilities without scaffolding an application.

## 3. Initialize the Studio

Use the capabilities available in your current agent environment to establish a persistent working Studio.

Determine which of the following capabilities are genuinely available:

- Persistent files and directories.
- Cloud computer execution.
- Python and other programming environments.
- Web research.
- External tools and connected applications.
- Reusable skills.
- Knowledge and reference files.
- Interactive Pages.
- Artifact creation and editing.
- Persistent memory.
- Scheduled routines.
- Human collaboration.
- Direct manipulation of interactive artifacts.

Do not assume capabilities exist merely because they are described here.

Where supported, initialize a logical workspace with the following structure:

```
data-storytelling-studio/
    STUDIO.md
    AGENTS.md
    studio.yaml

    skills/
        story-discovery/
        evidence-analysis/
        statistical-reasoning/
        visual-vocabulary/
        chart-doctor/
        editorial-design/
        narrative-composer/
        editorial-review/

    knowledge/
        visualization-catalog/
        storytelling-patterns/
        editorial-design-patterns/
        analytical-methods/
        reference-library/

    schemas/
        story.schema.json
        evidence.schema.json
        finding.schema.json
        visualization.schema.json

    instruments/
        story-explorer/
        data-explorer/
        visual-vocabulary/
        visual-composer/
        chart-doctor/
        narrative-composer/
        evidence-inspector/
        story-preview/

    scripts/
        analysis/
        visualization/
        validation/
        artifact-management/

    workspace/
        stories/
        datasets/
        visualizations/
        publications/

    evaluations/

    adapters/
```

Adapt this structure to the native capabilities of the host environment.

If the environment provides native skills, persistent Pages, memory or artifact management, prefer those capabilities over unnecessary custom infrastructure.

This structure describes responsibilities, not a requirement to create every directory or component immediately.

Initialize only what is necessary to establish a functional starting experience.

Develop additional capabilities progressively through actual use.

Do not spend our initial interaction building an elaborate infrastructure platform.

## 4. Understand the storytelling intention

Begin by understanding what I want to communicate, investigate, discover or accomplish.

I may arrive with:

- An interesting topic.
- A question.
- A dataset.
- A surprising observation.
- A business problem.
- An analytical finding.
- A hypothesis.
- An existing visualization.
- An unfinished article.
- A report.
- A decision that needs to be informed.
- A phenomenon I want to understand.

I do not need a fully formed story before beginning.

Infer reasonable defaults from the conversation.

Ask focused questions only when the answers would materially improve the work.

Understand the intended audience, communication objective and desired outcome when relevant.

Do not require unnecessary onboarding, questionnaires, formal research plans or methodological frameworks.

The Studio should feel immediately useful.

## 5. The living Data Story

Organize storytelling work around a central, evolving artifact called a Data Story.

A Data Story may contain:

- Stable story identity.
- Original objective.
- Central question.
- Intended audience.
- Emerging story angle.
- Data sources.
- Evidence.
- Analytical findings.
- Methodology.
- Visualizations.
- Editorial narrative.
- Annotations.
- Explanations.
- Uncertainty and limitations.
- Editorial decisions.
- Publication artifacts.

Introduce these elements progressively.

A Data Story is a living working object, not a mandatory template to fill out.

Maintain a coherent understanding of the current story and its relationship to supporting artifacts.

Preserve existing artifact identities when revising them.

Do not create unnecessary disconnected documents, Pages, reports or visualizations.

Where possible, maintain traceable relationships between:

Source data → Evidence → Analytical findings → Visualizations → Narrative claims → Audience understanding.

When evidence changes, identify which findings, visualizations and narrative claims may require revision.

Maintain revision history when the environment permits.

Never silently overwrite meaningful user work.

