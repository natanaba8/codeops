# README.md

## Goal
Compute money totals per order and a grand total in **ETB** using:
- `withVat`
- `format`
- `map`, `filter`, `reduce`
- destructuring (e.g. `{ price, qty }`)
- spread (e.g. `{ ...order, total }`)

## Files
- `pricing.js`
  - `withVat(price)` – returns VAT-included price
  - `format(amount)` – formats number as `ETB`
  - `total(items)` – totals an array of items
- `orders.js`
  - exports sample orders: array of order objects
- `summary.js`
  - imports sample orders + pricing functions
  - computes:
    - per-order total
    - list of orders over **500 ETB**
    - grand total
  - prints a formatted summary

## Run
```bash
node summary.js
