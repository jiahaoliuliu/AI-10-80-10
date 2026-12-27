package example.favorites

import android.widget.CheckBox

fun CheckBox.renderFavorite(state: FavoriteState, label: String, onChange: (Boolean) -> Unit) {
    text = label
    isChecked = state.saved
    isEnabled = !state.pending
    setOnClickListener {
        // Keep the host authoritative until it supplies the next state.
        isChecked = state.saved
        state.requestedChange()?.let(onChange)
    }
}
