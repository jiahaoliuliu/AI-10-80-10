fun main(args: Array<String>) {
    for ((flag, expected) in listOf(true to Route.COMPOSE, false to Route.XML, null to Route.XML)) {
        val owner = Favorites()
        check(owner.render(false, flag) == null)
        check(owner.starts.isEmpty() && owner.loads == 0)
        check(owner.render(true, flag) == State.LOADING)
        check(owner.starts == listOf(expected) && owner.loads == 1)
        when (args.single()) {
            "routing" -> check(owner.route == expected)
            "reentry" -> {
                owner.offset = 42
                repeat(5) { owner.render(true, false) }
                check(owner.offset == 42 && owner.route == expected)
                check(owner.starts.size == 1 && owner.loads == 1)
                val reopened = Favorites()
                reopened.render(true, false)
                check(reopened.starts == listOf(Route.XML))
            }
            "revocation" -> {
                owner.state = State.CONTENT
                check(owner.render(false, flag) == null && owner.route == null)
                owner.select(9)
                owner.state = State.ERROR
                owner.retry()
                check(owner.selections.isEmpty() && owner.loads == 1)
            }
            "actions" -> {
                for (state in listOf(State.EMPTY, State.ERROR)) {
                    owner.state = state
                    check(owner.render(true, flag) == state)
                }
                owner.retry()
                check(owner.loads == 2 && owner.state == State.LOADING)
                owner.state = State.CONTENT
                check(owner.render(true, flag) == State.CONTENT)
                owner.select(9)
                check(owner.selections == listOf(9) && owner.starts.size == 1)
            }
            else -> error("Unknown check")
        }
    }
}
