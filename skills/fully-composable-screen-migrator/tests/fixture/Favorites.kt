enum class Route { XML, COMPOSE }
enum class State { LOADING, EMPTY, ERROR, CONTENT }

// One instance represents a destination owner that survives view recreation.
class Favorites {
    var route: Route? = null
        private set
    val starts = mutableListOf<Route>()
    val selections = mutableListOf<Int>()
    var loads = 0
        private set
    var offset = 0
    var state = State.LOADING

    fun render(available: Boolean, migration: Boolean?): State? {
        if (!available) {
            route = null
            offset = 0
            return null
        }
        if (route == null) {
            val chosen = if (migration == true) Route.COMPOSE else Route.XML
            route = chosen
            starts.add(chosen)
            loads++
            state = State.LOADING
        }
        return state
    }

    fun retry() {
        if (route != null && state == State.ERROR) {
            loads++
            state = State.LOADING
        }
    }

    fun select(id: Int) {
        if (route != null && state == State.CONTENT) selections.add(id)
    }
}
