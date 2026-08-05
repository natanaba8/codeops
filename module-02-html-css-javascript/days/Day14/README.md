# Responsive Grid + Flexbox Menu (Target: desktop + mobile)

## Requirements
- .page is a Grid with rows auto / 1fr / auto.
- Navbar:
  - Flexbox layout (logo left, links right)
  - sticky to top
- Menu grid:
  - repeat(auto-fit, minmax(220px, 1fr))
- Cards:
  - Flexbox column layout
  - price pinned to the bottom
- “Popular” badge:
  - pinned to a card corner using relative + absolute
- Window resize:
  - reflows from wide to narrow

## Self-check list
1. Resize the browser from wide to narrow.
2. Confirm navbar stays stuck to the top while scrolling.
3. Confirm the menu cards reflow using auto-fit/minmax (no overlap).
4. Confirm each card's price aligns at the bottom of its card.
5. Confirm the “Popular” badge appears in the top-right corner of the popular card.
6. Confirm footer remains at the bottom (page uses grid skeleton rows).
