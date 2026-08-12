export const withVat = (price) => {
  const VAT_RATE = 0.15;

  const priceNumber = Number(price);
  const withVatPrice = priceNumber + priceNumber * VAT_RATE;

  return withVatPrice;
};

export const format = (amount) => {

  const number = Number(amount);

  return new Intl.NumberFormat("ET", {
    style: "currency",
    currency: "ETB",
    maximumFractionDigits: 2,
  }).format(number);
};

export const total = (items) => {
  return items.reduce((sum, item) => {
    const { price, qty } = item;

    return sum + withVat(price) * qty;
  }, 0);
};
