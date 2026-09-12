import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import { formatShelfKey, isProvisional } from './shelfKey.js'

describe('formatShelfKey', () => {
  it('returns null without an LCC class', () => {
    assert.equal(formatShelfKey({}), null)
    assert.equal(formatShelfKey({ cutter_number: 'S26' }), null)
  })

  it('falls back to legacy class plus Cutter', () => {
    assert.equal(
      formatShelfKey({ lcc_call_number: 'PN', cutter_number: 'S26' }),
      'PN S26',
    )
  })

  it('builds scheme A when language, who, or topic is present', () => {
    assert.equal(
      formatShelfKey({
        lcc_call_number: 'BL2017',
        subject_topic: 'kes',
        language: 'eng',
        shelf_who: 'Singh',
        publication_year: 1998,
      }),
      'BL2017.KES · eng · Singh · 1998',
    )
  })

  it('allows a broad class with no topic', () => {
    assert.equal(
      formatShelfKey({
        lcc_call_number: 'BL2017',
        language: 'pan',
        shelf_who: 'Sikh Missionary College',
      }),
      'BL2017 · pan · Sikh Missionary College',
    )
  })
})

describe('isProvisional', () => {
  it('is true only for the provisional status', () => {
    assert.equal(isProvisional({ classification_status: 'provisional' }), true)
    assert.equal(isProvisional({ classification_status: 'confirmed' }), false)
    assert.equal(isProvisional({}), false)
  })
})
