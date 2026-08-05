# README - Menu responsive stuff

## Files
- menu.html (menu section + dish cards)
- menu.css (responsive grid + card hover)
- README.md (this file)

## What I changed / added
- Added viewport meta tag in `menu.html`
- Made it mobile first:
  - 1 column by default
- Added responsive columns:
  - 768px and up = 2 columns
  - 1024px and up = 3 columns
- Added card hover animation:
  - hover = slight move up + slight scale
- Added reduced motion support:
  - if user wants reduced motion, hover animation is basically turned off

## Quick self-check
- [ ] Open the page and check the mobile view (~360px):
  - [ ] Menu should be 1 column
- [ ] Resize to 768px wide:
  - [ ] Menu should become 2 columns
- [ ] Resize to 1024px wide:
  - [ ] Menu should become 3 columns
- [ ] Hover over a card (desktop):
  - [ ] Card should lift up a little
  - [ ] Card should scale slightly
- [ ] Turn on “reduce motion” in your browser/system:
  - [ ] Hover animation should not do the lifting/scaling
- [ ] Resize from 360px to 1280px smoothly:
  - [ ] No weird jumps or broken layout
