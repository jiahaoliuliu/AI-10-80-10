package example.favorites

data class FavoriteState(val saved: Boolean, val pending: Boolean) {
    fun requestedChange(): Boolean? = if (pending) null else !saved
}
