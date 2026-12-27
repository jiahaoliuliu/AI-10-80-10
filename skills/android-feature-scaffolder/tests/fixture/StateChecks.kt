package example.favorites

fun main() {
    check(FavoriteState(saved = false, pending = false).requestedChange() == true)
    check(FavoriteState(saved = true, pending = false).requestedChange() == false)
    for (saved in listOf(false, true)) {
        check(FavoriteState(saved, pending = true).requestedChange() == null)
    }
}
