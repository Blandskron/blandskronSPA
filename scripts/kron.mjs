import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";

const { themes } = createRequire(import.meta.url)("@blandskron/design-system/tokens.json");
const path = new URL("../web/static/css/tokens.css", import.meta.url);
const css = readFileSync(path, "utf8");
const eol = css.includes("\r\n") ? "\r\n" : "\n";

// Contrato v2. Una actualización de la alfa exige revisar cada equivalencia.
const contract = {
  "space-1": "4px", "space-2": "8px", "space-3": "12px",
  "space-4": "16px", "space-6": "24px", "space-8": "32px",
  default: "44px", comfortable: "52px", radius: "8px",
  "button-radius": "8px", border: "1px", body: "1rem",
};
const lines = ["/* KDS inicio · generado con npm run build */"];
for (const [key, expected] of Object.entries(contract)) {
  const value = themes.light[key];
  assert.equal(value, expected, key);
  assert.equal(themes.dark[key], value, key + " cambia en oscuro");
  // Mantener escalado con las preferencias de tamaño del usuario.
  const relative = key.startsWith("space-") || ["default", "comfortable"].includes(key);
  const adapted = relative ? Number.parseFloat(value) / 16 + "rem" : value;
  lines.push("    --kron-" + key + ": " + adapted + ";");
}
lines.push("    /* KDS fin */");
const block = /\/\* KDS inicio[^]*?\/\* KDS fin \*\//g;
assert.equal(css.match(block)?.length, 1, "Se requiere un único bloque KDS");
const result = css.replace(block, lines.join(eol));
if (process.argv.includes("--check")) {
  assert.ok(result === css, "Regenera tokens.css con npm run build");
} else if (result !== css) {
  writeFileSync(path, result);
}

// Un bloque generado sin consumidores no constituye una integración.
if (process.argv.includes("--check")) {
  const aliases = new Map();
  for (const [, alias, key] of css.matchAll(/(--[\w-]+):\s*var\(--kron-([\w-]+)\);/g)) {
    assert.ok(Object.hasOwn(contract, key), "Token KDS desconocido: " + key);
    aliases.set(alias, key);
  }
  const used = new Set();
  for (const name of ["base", "components", "pages", "products", "admin"]) {
    const source = readFileSync(new URL(name + ".css", path), "utf8").replace(/\/\*[^]*?\*\//g, "");
    assert.ok(!source.includes("--kron-"), name + " debe consumir los alias corporativos");
    const refs = [...source.matchAll(/var\((--[\w-]+)\)/g)]
      .map(([, alias]) => aliases.get(alias)).filter(Boolean);
    assert.ok(refs.length, name + " no consume tokens compartidos");
    for (const ref of refs) used.add(ref);
    console.log(name + ".css: " + refs.length + " referencias a " + new Set(refs).size + " tokens");
  }
  assert.deepEqual(used, new Set(Object.keys(contract)), "Hay tokens sin uso en las hojas del sitio");
}
