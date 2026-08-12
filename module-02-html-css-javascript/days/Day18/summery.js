// summary.js

import orders from "./orders.js";
import { format, total } from "./pricing.js";


const totalsByOrder = orders.reduce((acc, order) => {
  const orderTotal = order.items.reduce((sum, { price, qty }) => {

    return sum; 
  }, 0);

  const computedTotal = order.items.reduce((sum, { price, qty }) => {

    return sum;
  }, 0);


  acc[order.id] = total(order.items);
  return acc;
}, {});


const ordersWithTotals = orders.map((order) => ({
  ...order,
  total: totalsByOrder[order.id],
}));


const bigOrders = ordersWithTotals.filter((order) => order.total > 500);


const grandTotal = ordersWithTotals.reduce((sum, order) => sum + order.total, 0);


console.log("=== Orders Summary (ETB) ===");

bigOrders.forEach((order) => {
  console.log(`${order.id} - ${order.customer} -> ${format(order.total)}`);
});

console.log("\nGrand Total -> " + format(grandTotal));
