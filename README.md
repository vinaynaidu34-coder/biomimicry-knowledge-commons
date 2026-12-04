# Biomimicry Knowledge Commons

An open, searchable public knowledge base connecting biological strategies with human design and engineering applications.

**Live project:** GitHub Pages deployment will be available after the workflow completes:
https://vinaynaidu34-coder.github.io/biomimicry-knowledge-commons/

## Current status

This is the initial working foundation. It includes:
- Responsive, mobile-friendly interface
- Search across organisms, mechanisms, domains, and applications
- Domain filtering and alphabetical sorting
- Expandable records with sources and review metadata
- Structured JSON data, separate from the presentation layer
- GitHub Actions deployment to GitHub Pages

The starter records are educational summaries, not a substitute for reading the linked primary research. Some source links point to broad discovery resources and should be replaced with record-specific references as the library matures.

## Project structure

```
index.html
styles.css
app.js
data/
  entries.json
  researchers.json
  applications.json
  RECOVERY_NOTES.md
.github/
  workflows/
    deploy.yml
```

## Knowledge record schema

The archive now separates three linked data collections:
- `data/entries.json`: organism and biological-strategy records
- `data/researchers.json`: researcher profiles and related application IDs
- `data/applications.json`: human applications, design prompts, status, limitations, and researcher links
- `data/RECOVERY_NOTES.md`: provenance, recovery scope, and unresolved gaps

Each record in `data/entries.json` uses:
- `id`: stable unique identifier
- `title`: concise strategy or application name
- `organism`, `scientificName`: source organism
- `domain`: human application domain
- `mechanism`: what the organism does and how
- `application`: human design or engineering transfer
- `impact`: potential value and relevant limitations
- `summary`: short card description
- `sources`: references with labels and URLs
- `keywords`: searchable terms
- `status`, `lastReviewed`: editorial metadata

## Contributing

1. Fork the repository.
2. Add or improve a record in `data/entries.json`.
3. Use a stable ID and include credible, specific sources.
4. Distinguish observed biological mechanisms from proposed human applications.
5. State uncertainty, boundary conditions, and limitations. Do not present an analogy as proven engineering performance.
6. Submit a pull request describing the evidence and changes.

## Evidence principles

- Prefer peer-reviewed primary literature, review papers, university research groups, and public scientific institutions.
- Cite the original study where possible, not only a secondary summary.
- Separate biological observation, engineering interpretation, and commercial claims.
- Record dates and revisit claims when evidence changes.
- Treat biomimicry as a design methodology, not a claim that every natural feature is optimal.

## Roadmap

1. Establish and validate a structured record schema.
2. Expand the library across biology, materials, architecture, medicine, agriculture, energy, and ecology.
3. Add source-quality and evidence-level metadata.
4. Add automated validation for records and links.
5. Build contribution review and update workflows.
6. Add richer search, cross-links, organism taxonomy, and downloadable datasets.

## License

A license should be selected before accepting substantial external contributions. Until then, repository contents remain subject to applicable copyright and other rights.