const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const key = crypto.randomBytes(32);
const document = Buffer.from('invoice 001');
const ivs = new Set();
for (let i = 0; i < 3; i++) {
  const iv = crypto.randomBytes(12);
  ivs.add(iv.toString('hex'));
  const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);
  const data = Buffer.concat([cipher.update(document), cipher.final()]);
  const tag = cipher.getAuthTag();
  assert.equal(tag.length, 16);
  function read() {
    const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);
    decipher.setAuthTag(tag);
    return Buffer.concat([decipher.update(data), decipher.final()]);
  }
  assert.deepEqual(read(), document);
  tag[0] ^= 1;
  assert.throws(read);
}
assert.equal(ivs.size, 3);
console.log('DOC05 OK');
