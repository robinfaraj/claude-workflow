// Run the same guest checks against the original and the recorded repair, offline.
import assert from "node:assert/strict"
import { spawnSync } from "node:child_process"
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs"
import { tmpdir } from "node:os"
import { join } from "node:path"

const read = file => readFileSync(new URL(file, import.meta.url), "utf8")
const original = read("guide.ts")
const repaired = original
  .replace("pages.set(id, page)", "pages.set(id, page)\n  rendered.delete(id)")
  .replace("if (cached) return cached\n  if (!page?.enabled) return null",
           "if (!page?.enabled) return null\n  if (cached) return cached")
assert.notEqual(original, repaired)

function run(dir, code, failures) {
  writeFileSync(join(dir, "guide.ts"), code)
  const { status, stdout, stderr, error } = spawnSync(process.execPath,
    ["--test", "--test-reporter=tap", "guide.test.mjs"], { cwd: dir, encoding: "utf8", timeout: 15000 })
  if (error) throw error
  const lines = stdout.split("\n")
  const trace = lines.find(line => line.includes('"request":"r42"'))
  const details = stdout + stderr
  assert.equal(status, failures ? 1 : 0, details)
  assert.ok(lines.includes("# fail " + failures) && lines.includes("# tests 3"), details)
  assert.ok(lines.includes("# pass " + (3 - failures)), details)
  assert.ok(trace?.includes('"shared":false,"cached":' + Boolean(failures)), details)
  if (failures) {
    assert.match(stdout, /not ok 1 - sharing can be withdrawn/)
    assert.match(stdout, /not ok 2 - access is restored/)
  }
  console.log((failures ? "Before" : "After ") + "   " + (3 - failures) + "/3 pass   " + trace.slice(2))
}

const dir = mkdtempSync(join(tmpdir(), "murch-guide-"))
try {
  writeFileSync(join(dir, "package.json"), '{"type":"module"}')
  writeFileSync(join(dir, "guide.test.mjs"), read("guest-cases.mjs"))
  run(dir, original, 2)
  run(dir, repaired, 0)
} finally {
  rmSync(dir, { recursive: true, force: true })
}
