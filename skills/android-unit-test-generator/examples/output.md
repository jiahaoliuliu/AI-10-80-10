# Illustrative responses

## Mapper fallback

Assume a local Kotlin fixture with a real UserMapper and value equality for User.

```kotlin
@Test
fun missingNameUsesFallback() {
    // Arrange
    val mapper = UserMapper()
    val input = UserDto(name = null)
    val expected = User(name = "Unknown")

    // Act
    val actual = mapper.map(input)

    // Assert
    assertEquals(expected, actual)
}
```

In the repository suite, use the injected mapper fake with a distinctive return value. Verify propagation only if uncovered. A defect in the fallback rule should fail the mapper case independently.

## One-time effect

Assume the fixture configures the shared dispatcher, supplies a successful save and owns ViewModel teardown.

```kotlin
@Test
fun saveOpensReceipt() = runTest {
    // Arrange
    val model = createViewModelWithSuccessfulSave("order-1")
    model.effects.test {
        // Act
        model.onEvent(Event.Save)

        // Assert
        assertEquals(Effect.OpenReceipt("order-1"), awaitItem())
    }
}
```

The subscriber is ready before Save. This checks the emitted effect. Actual screen navigation belongs to UI testing.

## Execution evidence

An up-to-date task provides no fresh execution count. Identify the selected variant and filters, then request a targeted rerun through the supported local command if fresh evidence is required. These examples do not claim a project run.

## Java boundary rows

Use the [parameterized Java example](../tests/fixture/src/test/java/ShippingTest.java). The cases 99, 100 and 101 expect 5, 0 and 0. Changing the comparison from inclusive to strict should break only the 100 row. Each row constructs its own calculator.

## Variant mismatch

Report the original run as undiscovered. Inspect the module's source sets, test engine, task list and qualified class name. Run the matching flavored unit task with the supported filter, then run that suite without the filter. Record each result independently.

## Scope of the sample

The [Kotlin fixture](../tests/fixture/src/test/java/BehaviorTest.kt) uses a small coroutine model to exercise a non-replaying effect. It does not instantiate an AndroidX ViewModel or verify lifecycle behavior. Its repository test supplies a controlled mapper result to isolate callers from fallback defects.
