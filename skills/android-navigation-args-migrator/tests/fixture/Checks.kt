fun main(args: Array<String>) {
    val first = mapOf("id" to "11")
    val second = mapOf("productId" to "22", "campaign" to "A + B & C", "tab" to "reviews")
    val owner = Owner()
    when (args.single()) {
        "compatibility" -> {
            val expected = Product(11, null, "overview")
            check(decode(first) == expected)
            check(decode(first + ("productId" to "11")) == expected)
            check(expected.fields() == mapOf("productId" to "11", "tab" to "overview"))
            check(decode(second)?.fields() == second)
        }
        "invalid" -> {
            val cases = listOf<Fields>(emptyMap(), first + second, first + ("productId" to null)) +
                listOf(null, " ", "0", "-1", "1a", "9223372036854775808", 11).map {
                    mapOf("productId" to it)
                }
            for (fields in cases) {
                val cold = Owner()
                cold.deliver(fields)
                check(cold.linkError && cold.loads == 0 && cold.failures.size == 1)
            }
        }
        "defaults" -> {
            check(decode(first) == Product(11, null, "overview"))
            for (key in listOf("campaign", "tab")) {
                for (value in listOf(null, "", " ", 42)) check(decode(first + (key to value)) == null)
            }
            check(decode(first + ("tab" to "unknown")) == null)
        }
        "recovery" -> {
            owner.deliver(first)
            owner.complete(1, "original")
            owner.deliver(mapOf("id" to "private-value"))
            check(owner.current?.id == 11L && owner.content == "original")
            check(owner.loads == 1 && !owner.linkError)
            check(owner.failures == listOf("invalid_arguments"))
        }
        "restore" -> {
            owner.deliver(first)
            owner.deliver(second)
            owner.complete(2, "latest")
            owner.complete(1, "stale")
            check(owner.content == "latest" && owner.loads == 2)
            owner.deliver(emptyMap())
            val restored = Owner()
            restored.deliver(checkNotNull(owner.current).fields())
            check(restored.current == Product(22, "A + B & C", "reviews"))
            check(restored.loads == 1 && restored.failures.isEmpty())
        }
        else -> error("Unknown check")
    }
}
