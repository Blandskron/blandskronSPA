import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";

const before = "test-results/antes/";
const after = "test-results/despues/";
const files = readdirSync(before);
assert.equal(files.length, 240);
assert.deepEqual(readdirSync(after), files);
const changes = [];
for (const file of files) {
  const a = readFileSync(before + file);
  const b = readFileSync(after + file);
  if (a.equals(b)) continue;
  if (file.endsWith(".json")) {
    const old = JSON.parse(a);
    const current = JSON.parse(b);
    // Única migración semántica admitida, los cuatro encabezados finales del pie.
    const headings = old.nodos.filter(([tag]) => /^H[1-6]$/.test(tag)).slice(-4);
    if (headings.every(([tag]) => tag === "H4")) {
      for (const node of headings) node[0] = "H2";
    }
    if (JSON.stringify(old) === JSON.stringify(current)) continue;
  }
  changes.push(file);
}
assert.deepEqual(changes, []);
console.log("120 PNG idénticos y 120 registros equivalentes");
