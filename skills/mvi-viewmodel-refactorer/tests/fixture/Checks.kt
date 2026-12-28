private class Host(migrated: Boolean) {
    val opened = mutableListOf<String>()
    private val old = if (migrated) null else Before { opened.add(it) }
    private val new = if (migrated) After { opened.add(it) } else null

    fun refresh() = old?.refresh() ?: new!!.onEvent(Event.Refresh)
    fun open(id: String) = old?.open(id) ?: new!!.onEvent(Event.Open(id))
    fun complete(id: Int, rows: List<String>?) =
        old?.complete(id, rows) ?: new!!.complete(id, rows)

    fun expect(requests: Int, state: State) {
        val actual = old?.let { State(it.rows, it.loading, it.failed) } ?: new!!.state
        check(actual == state) { "Expected $state, got $actual" }
        check((old?.requests ?: new!!.requests) == requests)
    }
}

fun main(args: Array<String>) {
    for (migrated in listOf(false, true)) {
        val host = Host(migrated)
        val rows = listOf("r7")
        host.expect(0, State())
        host.refresh()
        host.expect(1, State(loading = true))
        host.complete(1, rows)
        host.expect(1, State(rows))
        when (args.single()) {
            "refresh" -> {
                host.refresh()
                host.expect(2, State(rows, loading = true))
                host.complete(2, emptyList())
                host.expect(2, State())
            }
            "ordering" -> {
                host.refresh()
                host.refresh()
                host.complete(2, null)
                host.expect(3, State(rows, loading = true))
                host.complete(3, listOf("r8"))
                host.expect(3, State(listOf("r8")))
                host.refresh()
                host.refresh()
                host.complete(5, rows)
                host.complete(4, listOf("stale"))
                host.expect(5, State(rows))
                host.refresh()
                host.refresh()
                host.complete(7, rows)
                host.complete(6, null)
                host.expect(7, State(rows))
            }
            "retry" -> {
                host.refresh()
                host.complete(2, null)
                host.expect(2, State(rows, failed = true))
                host.refresh()
                host.expect(3, State(rows, loading = true))
                host.complete(3, rows)
                host.expect(3, State(rows))
            }
            "navigation" -> {
                check(host.opened.isEmpty())
                host.open("r7")
                repeat(2) { host.expect(1, State(rows)) }
                check(host.opened == rows)
            }
            else -> error("Unknown case")
        }
    }
}
