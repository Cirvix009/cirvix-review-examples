import {test} from 'node:test'
import assert from 'node:assert/strict'
import {check} from './search.mjs'
for (const version of ['previous', 'proposed', 'fixed']) {
  for (const late of [false, true]) {
    test(version + (late ? ' / older response last' : ' / normal order'), async () => {
      assert.equal(await check(version, late), 'camera')
    })
  }
}
