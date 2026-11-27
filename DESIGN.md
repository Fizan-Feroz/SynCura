---
name: SynCura
description: Research-prototype ICU monitoring dashboard with a calm, precise clinical work surface
colors:
  brand: "#117D8C"
  brand-light: "#159EAF"
  brand-dark: "#0D6470"
  light-background: "#F4F7F8"
  light-surface-muted: "#E8EFF0"
  light-text: "#12343B"
  dark-background: "#0C1B20"
  dark-surface: "#12282E"
  dark-surface-raised: "#19363D"
  live-green: "#258A62"
  warning-amber: "#986617"
  critical-red: "#B33D3A"
typography:
  display:
    fontFamily: "Atkinson Hyperlegible, sans-serif"
    fontSize: "clamp(3rem, 5.5vw, 5.6rem)"
    fontWeight: 800
    lineHeight: 1.03
    letterSpacing: "-0.045em"
  body:
    fontFamily: "Atkinson Hyperlegible, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Atkinson Hyperlegible, sans-serif"
    fontSize: "12px"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "0.01em"
  mono:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
rounded:
  sm: "8px"
  md: "12px"
  pill: "999px"
spacing:
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "30px"
components:
  sidebar:
    backgroundColor: "{colors.dark-surface}"
    textColor: "#E8F3F4"
    rounded: "{rounded.sm}"
    padding: "28px 22px"
  primary-button:
    backgroundColor: "{colors.brand}"
    textColor: "#FFFFFF"
    rounded: "{rounded.sm}"
    padding: "12px 24px"
  panel:
    backgroundColor: "{colors.light-background}"
    textColor: "{colors.light-text}"
    rounded: "{rounded.md}"
    padding: "24px"
---

# Design System: SynCura

## Overview

SynCura uses a flat clinical operations language: tinted neutrals, teal identity, hairline borders, compact information density, and explicit semantic state colors. The dashboard is a focused ICU work surface; the landing page demonstrates the real synthetic workflow without invented social proof.

The system uses one shared token set for light and dark themes, Atkinson Hyperlegible for UI and display text, JetBrains Mono for measurements and IDs, and hand-built SVG visualizations. The landing surface has more expressive spacing and typography, but it remains factual and restrained.

**Key Characteristics:**
- Teal clinical identity with a dark sidebar.
- Card- and panel-based dashboard composition.
- Atkinson Hyperlegible UI/display type and JetBrains Mono for measurements.
- 6px controls and 8px panels with hairline borders.
- Purposeful motion with reduced-motion support and no infinite decorative effects.
- Hand-built SVG waveforms and risk visualizations.

## Colors

The current palette starts from a muted teal brand and uses dark blue-green surfaces, pale blue-gray light surfaces, green live status, and red risk signaling.

### Primary
- **Clinical Teal** (#117D8C): Primary brand and action color.
- **Bright Teal** (#159EAF): Highlight, gradient endpoint, and active accent.
- **Deep Teal** (#0D6470): Dark brand variation.

### Neutral
- **Light Canvas** (#F4F7F8): Global light page background.
- **Ink** (#12343B): Main light-theme text.
- **Dark Canvas** (#0C1B20): Dark-theme page background.
- **Dark Surface** (#12282E): Dark-theme panel surface.
- **Cloud White** (#E8F3F4): Light text against dark surfaces.

### Named Rules
**The Teal Identity Rule.** Teal is the primary brand signal; red and green currently carry risk and live-state semantics.

## Typography

**Display Font:** Atkinson Hyperlegible (with sans-serif fallback)
**Body Font:** Atkinson Hyperlegible (with sans-serif fallback)
**Label/Mono Font:** JetBrains Mono

**Character:** The operational UI is compact and legible, while the welcome page uses a large, tightened display headline and a restrained one-time preview reveal.

### Hierarchy
- **Display** (800, `clamp(3rem, 5.5vw, 5.6rem)`, 1.03): Welcome-page headline.
- **Headline** (800, up to 52px, 1.02): Operational page titles.
- **Title** (700, 18px): Section and panel headings.
- **Body** (400, 16px, 1.5): Dashboard and explanatory copy.
- **Label** (800, 12px, 1.2, slight tracking): Eyebrows, status labels, and compact metadata.

## Layout

The operational shell uses a 256px sticky sidebar beside a fluid main surface with 32px to 40px padding. At 1024px and below, the sidebar becomes a top navigation strip. Dashboard content is arranged through responsive grids and panel groups. The landing page uses a 1400px centered container, a two-column hero on desktop, and a single-column flow below 768px.

The current spacing vocabulary is mostly 8px-based, with common values around 14px, 16px, 22px, 24px, 28px, and 30px. The welcome page uses larger section spacing and more generous hero padding than the dashboard.

## Elevation & Depth

The system uses flat surfaces, tonal layering, hairline borders, and restrained panel shadows. Blur and translucent navigation are not part of the shipped direction. Motion and state changes carry hierarchy more often than elevation.

### Shadow Vocabulary
- **Panel:** `0 1px 2px rgba(18, 52, 59, 0.05), 0 8px 24px rgba(18, 52, 59, 0.06)` in light mode.
- **Dark panel:** `0 1px 2px rgba(0, 0, 0, 0.28), 0 10px 28px rgba(0, 0, 0, 0.16)`.

## Shapes

Controls use 6px corners and panels use 8px corners. Theme toggles use pill geometry. Borders are thin and semantic in both themes. Gradient text and decorative blur are not part of the shipped system.

## Components

### Buttons
- **Shape:** Rounded 8px for primary and secondary actions; pill for theme toggles.
- **Primary:** Solid teal background with white text.
- **Hover / Focus:** Color, opacity, and transform changes use explicit properties; focus uses a visible teal ring.
- **Secondary / Ghost:** Light or surface-colored background with teal border and text.

### Cards / Containers
- **Shape:** White or dark surface, 8px to 12px radius, thin border, and soft shadow.
- **Behavior:** Dashboard cards group scan-oriented metrics; welcome cards use more decorative treatment.

### Navigation
- **Shell:** Sticky dark sidebar with compact text navigation and a live-stream status block.
- **Landing:** Sticky solid top navigation with anchor links and the shared theme toggle.

### Data Visualizations
- **Style:** Hand-built SVG sparklines, waveforms, risk dials, and bars.
- **Semantics:** Color and labels communicate risk, live state, and vital categories.

## Do's and Don'ts

### Do
- Preserve the SynCura name, logo asset, teal identity, synthetic-data disclaimer, and research-prototype qualifiers.
- Keep SVG visualizations and make their meaning legible in both themes.
- Maintain readable panel grouping and responsive behavior.

### Don't
- Treat this incumbent record as approval for its duplicated tokens, gradient-heavy welcome styling, generic icon tiles, or unbounded animation.
- Present synthetic simulation output as prospective clinical evidence.
- Add new dependencies without checking the existing package first.
