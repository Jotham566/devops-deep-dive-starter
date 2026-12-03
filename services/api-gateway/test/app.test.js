import { test } from "node:test";
import assert from "node:assert/strict";
import request from "supertest";
import { app } from "../src/app.js";
import { formatUGX, wordCount } from "../src/utils.js";

test("formatUGX adds the currency and thousands separators", () => {
  assert.equal(formatUGX(15000), "UGX 15,000");
});

test("formatUGX rejects negative amounts", () => {
  assert.throws(() => formatUGX(-5));
});

test("wordCount counts words and ignores extra spaces", () => {
  assert.equal(wordCount("  ship   it today "), 3);
});

test("GET /health returns ok", async () => {
  const res = await request(app).get("/health");
  assert.equal(res.status, 200);
  assert.deepEqual(res.body, { status: "ok" });
});

test("GET /api/price formats the amount", async () => {
  const res = await request(app).get("/api/price?amount=2500");
  assert.equal(res.body.formatted, "UGX 2,500");
});

test("POST /api/sentiment returns 503 when MODEL_URL is missing", async () => {
  delete process.env.MODEL_URL;
  const res = await request(app).post("/api/sentiment").send({ text: "hello" });
  assert.equal(res.status, 503);
});
