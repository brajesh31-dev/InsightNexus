# Accessibility

The dashboard uses native labeled select controls, a button, semantic headings, a skip link, a status region and an expandable exact-value table. Focus outlines are visible. The chart has an accessible label and accompanying explanation; the data table provides an alternative to its visual encoding. The stylesheet supports reduced motion and responsive layouts.

## Test evidence

Chromium checks exercise the skip link, focus transfer to main, tab order to the domain selector, visible focus, filtered table row counts, export, reduced-motion preference and horizontal viewport overflow at 1440×900 and 390×844. The mobile context enables touch emulation; this is not physical hardware or a complete touch-specific audit.

## Manual review checklist

- Navigate all controls using only a keyboard and confirm focus is never trapped.
- Read chart descriptions and table headers with a screen reader.
- Check contrast, browser zoom and narrow viewport text wrapping.
- Confirm status messages are announced and download behavior is understandable.
- Verify missing months are not represented as zero and units are not communicated solely by color.

These manual screen-reader, zoom, contrast and hardware checks are not all established by the automated tests. No WCAG certification or full conformance claim is made. Report reproducible barriers through [support](../SUPPORT.md), using fictional data only.
