const crypto = require("crypto");
const assert = require("assert/strict");

// Synthetic checksum for discovery testing. No passwords or signing keys.
const digest = crypto.createHash("sha256").update("abc").digest("hex");
assert.equal(digest, "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
console.log("Checksum verified");
