typealias Fields = Map<String, Any?>

data class Product(val id: Long, val campaign: String?, val tab: String) {
    fun fields(): Map<String, String> {
        val values = mutableMapOf("productId" to id.toString(), "tab" to tab)
        if (campaign != null) values["campaign"] = campaign
        return values
    }
}

fun decode(fields: Fields): Product? {
    val keys = listOf("productId", "id").filter { it in fields }
    val ids = keys.map { key ->
        val raw = fields[key] as? String ?: return null
        if (!raw.matches(Regex("[0-9]+"))) return null
        raw.toLongOrNull()?.takeIf { it > 0 } ?: return null
    }
    val id = ids.distinct().singleOrNull() ?: return null
    val campaign = if ("campaign" in fields) {
        (fields["campaign"] as? String)?.takeIf { it.isNotBlank() } ?: return null
    } else null
    val tab = fields.getOrDefault("tab", "overview") as? String ?: return null
    if (tab !in setOf("overview", "reviews")) return null
    return Product(id, campaign, tab)
}

class Owner {
    var current: Product? = null
        private set
    var loads = 0
        private set
    var content: String? = null
        private set
    val failures = mutableListOf<String>()
    val linkError get() = current == null && failures.isNotEmpty()

    fun deliver(fields: Fields) {
        val product = decode(fields)
        if (product == null) {
            failures.add("invalid_arguments")
            return
        }
        current = product
        content = null
        loads++
    }

    fun complete(requestNumber: Int, result: String) {
        if (current != null && requestNumber == loads) content = result
    }
}
