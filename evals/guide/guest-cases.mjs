import { test } from "node:test"
import assert from "node:assert/strict"
import { save, guest } from "./guide.ts"

test("sharing can be withdrawn after someone has used the link", () => {
  save("blue", { enabled: true, version: "v6" })
  assert.equal(guest("blue", "r41"), "v6")
  save("blue", { enabled: false, version: "v6" })
  assert.equal(guest("blue", "r42"), null)
})
test("access is restored on the same link with the new revision", () => {
  save("green", { enabled: true, version: "v1" })
  assert.equal(guest("green", "r43"), "v1")
  save("green", { enabled: false, version: "v1" })
  save("green", { enabled: true, version: "v2" })
  assert.equal(guest("green", "r44"), "v2")
})
test("a link that has never been shared stays private", () => {
  save("coral", { enabled: false, version: "v3" })
  assert.equal(guest("coral", "r45"), null)
})
