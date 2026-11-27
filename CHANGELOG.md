# Frontend Redesign Changelog

## 2026-09-25

### Changed
- Added shared light/dark tokens in `frontend/src/theme/tokens.css`.
- Added self-hosted Atkinson Hyperlegible and JetBrains Mono fonts through `@fontsource`.
- Wired the existing Tailwind packages with `tailwind.config.js` and `postcss.config.js` because training screens already depend on utility classes.
- Unified landing-page theme state with the app shell.
- Replaced sidebar glyphs and architecture emojis with SVG icons.
- Added skip navigation, visible focus treatment, table header scopes, live alert status, progress semantics, pressed states, and keyboard-operable training and architecture controls.
- Replaced the landing six-card feature grid with factual workflow rows and answer-first copy.
- Reduced motion to purposeful entry, state, and visibility-aware live status motion; removed gradient text, decorative stripes, width animation, and transition-all declarations.
- Added `frontend/src/motion/usePageVisibility.js` and motion CSS utilities.

### Skill Checks
- `ui-ux-pro-max`: used for palette, typography, dashboard density, chart, and accessibility evidence.
- `web-ai-slop`: rejected neumorphism, testimonial patterns, gradient buttons, generic icon grids, purple utility styling, emoji icons, and decorative gradients.
- `aeo-geo-writing`: used for answer-first landing copy and factual metric presentation.
- Impeccable detector: final result `[]` (no findings).
- Baseline detector count was not captured because the installed Impeccable runtime explicitly requires detector execution after the finished UI.

### Deliberate Exceptions
- Existing clinical/model wording mismatches remain unchanged by request: the landing preview still says Sepsis, average lead time remains simulation-derived, and the AUC metric remains as originally presented.
- Existing factual architecture and performance claims were not reinterpreted beyond visual and semantic cleanup.

### Verification
- `npm.cmd run build` passes.
- Pylance/VS Code diagnostics report no errors in changed JSX, JS, or CSS files.
- Playwright CLI Chromium was installed outside the project with `npx.cmd playwright install chromium`.
- Captured and reviewed 40 screenshots for `/`, `/dashboard`, `/waveforms`, `/training`, and `/architecture` at 375, 768, 1024, and 1440px in both themes. No obvious clipping, overflow, or broken sidebar collapse was found.
- Final Impeccable detector result: `[]`.
- `npm.cmd audit fix` was applied without `--force` in commit `1159bb0d` (`chore: npm audit fix`).
- Remaining audit issues: `esbuild` requires Vite 8 via `--force`; React Router requires v7 via `--force`. Neither was applied.
