export const CLASSIFICATION_PROVISIONAL = 'provisional'
export const CLASSIFICATION_CONFIRMED = 'confirmed'

export const SUBJECT_TOPICS = [
  { code: 'KES', label: 'Kesh / uncut hair' },
  { code: 'REH', label: 'Rehat / maryada' },
  { code: 'GUR', label: 'Gurbani / scripture' },
  { code: 'JAN', label: 'Janamsakhi / Guru biography' },
  { code: 'HIS', label: 'Sikh / Indic history' },
  { code: 'RIT', label: 'Rites and customs' },
  { code: 'PIC', label: 'Picture / early reader' },
  { code: 'FAI', label: 'Fairy / folk tale' },
  { code: 'GAM', label: 'Games / annuals' },
  { code: 'COL', label: 'Colouring / activity' },
  { code: 'LLM', label: 'Computing / language models' },
  { code: 'MUS', label: 'Music' },
  { code: 'REF', label: 'Reference / dictionary' },
  { code: 'SCH', label: 'Schoolwork' },
]

export function formatShelfKey(book) {
  if (!book) return null
  const lcc = (book.lcc_call_number || '').trim()
  if (!lcc) return null

  const topic = (book.subject_topic || '').trim().toUpperCase()
  const subject = topic ? `${lcc}.${topic}` : lcc
  const lang = (book.language || '').trim().toLowerCase()
  const who = (book.shelf_who || '').trim()
  const year = book.publication_year != null && book.publication_year !== ''
    ? String(book.publication_year)
    : ''

  if (who || year || lang || topic) {
    return [subject, lang, who, year].filter(Boolean).join(' · ')
  }

  const cutter = (book.cutter_number || '').trim()
  return cutter ? `${lcc} ${cutter}` : lcc
}

export function isProvisional(book) {
  return book?.classification_status === CLASSIFICATION_PROVISIONAL
}
