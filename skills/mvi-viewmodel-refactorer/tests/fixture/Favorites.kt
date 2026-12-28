data class State(
    val rows: List<String> = emptyList(),
    val loading: Boolean = false,
    val failed: Boolean = false
)

// Each refresh gets a sequential ID. The host delivers callbacks serially.
class Before(private val navigate: (String) -> Unit) {
    var rows = emptyList<String>()
    var loading = false
    var failed = false
    var requests = 0

    fun refresh() {
        requests++
        loading = true
        failed = false
    }

    fun complete(id: Int, result: List<String>?) {
        if (id != requests || !loading) return
        loading = false
        failed = result == null
        if (result != null) rows = result
    }

    fun open(id: String) = navigate(id)
}

sealed interface Event {
    object Refresh : Event
    data class Open(val id: String) : Event
}

class After(private val navigate: (String) -> Unit) {
    var state = State()
        private set
    var requests = 0
        private set

    fun onEvent(event: Event) {
        when (event) {
            Event.Refresh -> {
                requests++
                state = state.copy(loading = true, failed = false)
            }
            is Event.Open -> navigate(event.id)
        }
    }

    internal fun complete(id: Int, result: List<String>?) {
        if (id != requests || !state.loading) return
        state = State(rows = result ?: state.rows, failed = result == null)
    }
}
