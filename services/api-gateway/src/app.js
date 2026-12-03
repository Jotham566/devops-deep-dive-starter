import express from "express";
import { formatUGX, wordCount } from "./utils.js";

export const app = express();
app.use(express.json());

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

app.get("/api/price", (req, res) => {
  const amount = Number(req.query.amount);
  try {
    res.json({ formatted: formatUGX(amount) });
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

// Forwards text to the Python model service. MODEL_URL is set in compose.yaml.
app.post("/api/sentiment", async (req, res) => {
  const modelUrl = process.env.MODEL_URL;
  if (!modelUrl) {
    return res.status(503).json({ error: "MODEL_URL is not set" });
  }
  const text = req.body?.text ?? "";
  try {
    const response = await fetch(`${modelUrl}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    const prediction = await response.json();
    res.status(response.status).json({ ...prediction, words: wordCount(text) });
  } catch {
    res.status(502).json({ error: "model service unreachable" });
  }
});
