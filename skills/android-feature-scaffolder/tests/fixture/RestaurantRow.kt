package example.favorites

import android.widget.CheckBox

class RestaurantRow(private val favorite: CheckBox) {
    fun bind(state: FavoriteState, localizedLabel: String, onChange: (Boolean) -> Unit) {
        favorite.renderFavorite(state, localizedLabel, onChange)
    }
}
