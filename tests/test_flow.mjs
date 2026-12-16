import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { runInNewContext } from 'node:vm'

const flow = JSON.parse(readFileSync(new URL('../node-red/kennelpulse.json', import.meta.url)))
const fn = flow.find(node => node.type === 'function')
const expected = execFileSync('python3', ['-m', 'kennelpulse.demo', '--json'], { encoding: 'utf8' })
  .trim().split('\n').map(line => JSON.parse(line))

for (const reading of expected) reading.observedAt = new Date(reading.observedAt).toISOString()

for (const api of [undefined, 'http://127.0.0.1:8000']) {
  test(api ? 'Replay with HTTP delivery' : 'Replay in Debug only', () => {
    const readings = []
    let now = Date.parse(expected[0].observedAt)
    const sandbox = {
      context: new Map(),
      env: { get: key => key === 'KENNELPULSE_API_URL' ? api : undefined },
      Date: class extends Date { constructor() { super(now) } },
      setTimeout(next, ms) { now += ms; next() },
      node: {
        status() {}, done() {},
        send([debug, request]) {
          readings.push(debug.payload)
          if (api) {
            assert.equal(request.url, api + '/api/v1/readings')
            assert.equal(request.payload, debug.payload)
          } else assert.equal(request, null)
        },
      },
    }
    runInNewContext('(function () {' + fn.func + '})()', sandbox)
    assert.equal(readings.length, 65)
    assert.deepEqual(structuredClone(readings), expected)
    assert.equal(sandbox.context.get('running'), false)
  })
}
