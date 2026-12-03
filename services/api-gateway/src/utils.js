// Format a number as Ugandan shillings, e.g. 15000 -> "UGX 15,000"
export function formatUGX(amount) {
  if (typeof amount !== "number" || Number.isNaN(amount) || amount < 0) {
    throw new Error("amount must be a non-negative number");
  }
  return `UGX ${Math.round(amount).toLocaleString("en-US")}`;
}

// Count the words in a piece of text
export function wordCount(text) {
  return text.trim().split(/\s+/).filter(Boolean).length;
}
