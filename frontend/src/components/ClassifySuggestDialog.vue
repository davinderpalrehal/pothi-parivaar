<template>
  <v-dialog :model-value="modelValue" @update:model-value="handleModelValue" max-width="520" persistent>
    <v-card v-if="book">
      <v-toolbar color="primary" density="compact">
        <v-toolbar-title class="text-subtitle-1 font-weight-bold">
          <v-icon icon="mdi-bookshelf" class="mr-2"></v-icon>
          Classify "{{ book.title }}"
        </v-toolbar-title>
        <v-spacer></v-spacer>
        <v-btn icon="mdi-close" variant="text" @click="close"></v-btn>
      </v-toolbar>

      <v-card-text class="pt-4">
        <div v-if="isLoading" class="text-center py-6">
          <v-progress-circular indeterminate color="primary"></v-progress-circular>
        </div>

        <template v-else-if="needsAuthorChoice">
          <v-alert type="info" variant="tonal" density="compact" class="mb-3">
            This book has multiple authors. Pick whose name should be the
            tie-break on the shelf key.
          </v-alert>
          <v-radio-group v-model="selectedAuthorId" hide-details>
            <v-radio
              v-for="author in authorChoices"
              :key="author.id"
              :value="author.id"
              :label="authorDisplayName(author)"
            ></v-radio>
          </v-radio-group>
        </template>

        <template v-else>
          <v-alert
            v-if="hasNoClassSignal"
            type="warning"
            variant="tonal"
            density="compact"
            class="mb-3"
            text="Nothing in the title or genres matched, so the LCC class is only a fallback. Leave the topic blank if you are unsure — an adult can refine it later."
          ></v-alert>
          <v-alert
            v-else
            type="info"
            variant="tonal"
            density="compact"
            class="mb-3"
            text="Subject first, then language, then who wrote or published it, then year. Kids can save a provisional guess; an adult confirms it."
          ></v-alert>

          <v-row density="compact">
            <v-col cols="12" sm="6">
              <v-text-field
                v-model="editableLcc"
                label="LCC class"
                variant="outlined"
                density="comfortable"
                hint="Broad neighborhood, e.g. BL2017"
                persistent-hint
              ></v-text-field>
            </v-col>
            <v-col cols="12" sm="6">
              <v-select
                v-model="editableTopic"
                :items="topicItems"
                item-title="label"
                item-value="code"
                label="Topic (optional)"
                variant="outlined"
                density="comfortable"
                clearable
                hint="Skip if you are not sure yet"
                persistent-hint
              ></v-select>
            </v-col>
            <v-col cols="12">
              <v-text-field
                v-model="editableWho"
                label="Author or institution"
                variant="outlined"
                density="comfortable"
                hint="Tie-break only — a person or a publishing house"
                persistent-hint
              ></v-text-field>
            </v-col>
          </v-row>

          <div v-if="previewKey" class="text-body-2 mt-3">
            Badge:
            <strong>{{ previewKey }}</strong>
          </div>
        </template>

        <v-alert v-if="errorText" type="error" variant="tonal" density="compact" class="mt-2">
          {{ errorText }}
        </v-alert>
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions class="pa-3 justify-end">
        <v-btn variant="plain" @click="close">Cancel</v-btn>
        <v-btn
          v-if="needsAuthorChoice"
          color="primary"
          variant="flat"
          :disabled="!selectedAuthorId"
          :loading="isLoading"
          @click="fetchSuggestion(selectedAuthorId)"
        >
          Suggest
        </v-btn>
        <template v-else>
          <v-btn
            color="amber-darken-2"
            variant="tonal"
            :disabled="!editableLcc.trim()"
            :loading="isSaving"
            @click="save('provisional')"
          >
            Save provisional
          </v-btn>
          <v-btn
            color="primary"
            variant="flat"
            :disabled="!editableLcc.trim()"
            :loading="isSaving"
            @click="save('confirmed')"
          >
            Confirm
          </v-btn>
        </template>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import api from '../services/api'
import { hasNoClassSignal as classSourceHasNoSignal } from '../utils/classification'
import { formatShelfKey, SUBJECT_TOPICS } from '../utils/shelfKey'

const props = defineProps({
  modelValue: Boolean,
  book: Object,
})

const emit = defineEmits(['update:modelValue', 'refresh'])

const isLoading = ref(false)
const isSaving = ref(false)
const needsAuthorChoice = ref(false)
const authorChoices = ref([])
const selectedAuthorId = ref(null)
const editableLcc = ref('')
const editableCutter = ref('')
const editableTopic = ref(null)
const editableWho = ref('')
const errorText = ref('')
const classSource = ref('')

const topicItems = SUBJECT_TOPICS
const hasNoClassSignal = computed(() => classSourceHasNoSignal(classSource.value))
const previewKey = computed(() =>
  formatShelfKey({
    lcc_call_number: editableLcc.value,
    subject_topic: editableTopic.value,
    language: props.book?.language,
    shelf_who: editableWho.value,
    publication_year: props.book?.publication_year,
    cutter_number: editableCutter.value,
  })
)

function authorDisplayName(author) {
  return [author.first_name, author.middle_name, author.last_name]
    .filter((part) => part && part.trim())
    .join(' ')
}

function lastNameOf(author) {
  const last = (author.last_name || '').trim()
  if (last && last !== ' ') return last
  return (author.first_name || '').trim()
}

function defaultWho() {
  const authors = props.book?.authors || []
  if (authors.length === 1) return lastNameOf(authors[0])
  if (selectedAuthorId.value) {
    const match = authors.find((item) => item.id === selectedAuthorId.value)
    if (match) return lastNameOf(match)
  }
  if (props.book?.shelf_who) return props.book.shelf_who
  if (props.book?.publisher?.name) return props.book.publisher.name
  return ''
}

function errorMessage(err, fallback) {
  const detail = err?.response?.data?.detail
  if (typeof detail === 'string') return detail
  if (detail && typeof detail === 'object' && typeof detail.message === 'string') return detail.message
  return fallback
}

function resetState() {
  isLoading.value = false
  isSaving.value = false
  needsAuthorChoice.value = false
  authorChoices.value = []
  selectedAuthorId.value = null
  editableLcc.value = ''
  editableCutter.value = ''
  editableTopic.value = props.book?.subject_topic || null
  editableWho.value = ''
  errorText.value = ''
  classSource.value = ''
}

async function fetchSuggestion(primaryAuthorId = null) {
  if (!props.book) return
  isLoading.value = true
  errorText.value = ''
  classSource.value = ''
  try {
    const res = await api.suggestClassification(props.book.id, primaryAuthorId)
    needsAuthorChoice.value = false
    editableLcc.value = res.data.lcc_call_number
    editableCutter.value = res.data.cutter_number
    classSource.value = res.data.class_source || ''
    if (primaryAuthorId) selectedAuthorId.value = primaryAuthorId
    editableWho.value = props.book.shelf_who || defaultWho()
    if (props.book.subject_topic) editableTopic.value = props.book.subject_topic
  } catch (err) {
    const detail = err?.response?.data?.detail
    if (err?.response?.status === 422 && detail?.authors) {
      needsAuthorChoice.value = true
      authorChoices.value = detail.authors
      selectedAuthorId.value = null
    } else {
      errorText.value = errorMessage(err, 'Failed to compute a classification suggestion')
    }
  } finally {
    isLoading.value = false
  }
}

async function save(status) {
  if (!props.book || isSaving.value) return
  isSaving.value = true
  errorText.value = ''
  try {
    const res = await api.updateBook(props.book.id, {
      lcc_call_number: editableLcc.value.trim(),
      cutter_number: editableCutter.value.trim() || undefined,
      subject_topic: editableTopic.value || '',
      shelf_who: editableWho.value.trim(),
      classification_status: status,
    })
    emit('refresh', res.data)
    emit('update:modelValue', false)
  } catch (err) {
    errorText.value = errorMessage(err, 'Failed to save the classification')
  } finally {
    isSaving.value = false
  }
}

function close() {
  emit('update:modelValue', false)
}

function handleModelValue(value) {
  emit('update:modelValue', value)
}

watch(
  () => [props.modelValue, props.book?.id],
  ([open]) => {
    if (!open) return
    resetState()
    fetchSuggestion()
  }
)
</script>
