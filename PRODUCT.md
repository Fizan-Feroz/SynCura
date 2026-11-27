# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary users are clinicians scanning a simulated ICU patient queue and reviewing risk, vitals, alerts, and explanations at a glance. Secondary users are reviewers evaluating the research prototype and its model workflow during a demonstration.

## Product Purpose

SynCura is a research-prototype ICU monitoring system that presents simulated patient vitals, locally simulated risk scores, alerts, NEWS2 comparisons, and model-training workflows in a React dashboard backed by a FastAPI service. Its success is clear, rapid understanding of patient state and transparent communication of what is simulated versus model-backed.

## Positioning

The product combines an attention-based LSTM ensemble workflow with a clinician-oriented monitoring surface and explainability views. The frontend is a demonstration surface: its patient data and live updates are client-side simulation and are not a clinical monitoring service.

## Operating Context

The web app is used in a browser during development, review, and demonstration. The dashboard supports a ranked patient queue, scenario simulation, vital and risk trend views, explainability views, training configuration and progress monitoring, and an architecture overview. The optional FastAPI backend provides ingestion, metrics, patient, explanation, and training endpoints.

## Capabilities and Constraints

- React 18 with Vite 5 and react-router-dom 6.
- Routes include the welcome page, dashboard, simulated data, waveforms, training list, training configuration, training monitor, and architecture.
- Client-side simulation is the source of the live patient queue and does not replace or read back the backend model score.
- The documented model predicts in-hospital mortality risk from 12 features over a 90-minute window using a three-model ensemble.
- Keep simulation, research-prototype, and not-HIPAA-ready qualifiers visible and legible.
- Preserve existing routes, API calls, props, simulation logic, metrics, thresholds, labels' meaning, and factual claims unless explicitly approved otherwise.
- Keep SVG charts; do not add a chart library.
- No casual new dependencies.

## Frontend Implementation

- Shared light/dark semantic tokens live in `frontend/src/theme/tokens.css`.
- Motion utilities live in `frontend/src/motion/`; motion must avoid `transition: all` and respect reduced motion.
- Atkinson Hyperlegible and JetBrains Mono are self-hosted through approved `@fontsource` dependencies.
- The frontend uses Tailwind utility classes through `frontend/tailwind.config.js` and `frontend/postcss.config.js`, alongside the existing CSS surface styles.
- The simulation banner and research-prototype qualifiers remain visible; the frontend must not invent clinical metrics or claims.

## Brand Commitments

The product name is SynCura. Preserve `frontend/src/assets/syncura-logo.png` and the existing teal brand starting point (`#117D8C`, `#159EAF`, `#0D6470`) while allowing a considered retuning derived from those values. The visual direction is calm, precise, clinical, and trustworthy, with light and dark themes as equal first-class modes.

## Evidence on Hand

- Research and model facts: `README.md`, `AGENTS.md`, `ml/deployed_manifest.json`, and `ml/metrics.json` where present.
- Frontend behavior and synthetic data: `frontend/src/App.jsx`, `frontend/src/simulationContext.jsx`, `frontend/src/mimicDemoPatients.json`, and the components under `frontend/src/components/`.
- Brand asset: `frontend/src/assets/syncura-logo.png`.
- No real prospective clinical outcomes, customer proof, certifications, or production clinical deployment evidence are present; do not invent them.

## Product Principles

- Patient-safety clarity comes before decoration.
- Synthetic data and research status stay explicit at the point of use.
- Surface the highest-risk patient state quickly, with supporting context nearby.
- Explain model behavior without presenting simulation or derived heuristics as clinical truth.
- Keep repeated workflows fast, keyboard-operable, and readable in both themes.

## Accessibility & Inclusion

The redesign must target accessible contrast for text and interface parts, visible keyboard focus, keyboard-operable controls, resilient reflow at narrow widths, text alternatives for SVG charts, and reduced-motion behavior that preserves all information.
