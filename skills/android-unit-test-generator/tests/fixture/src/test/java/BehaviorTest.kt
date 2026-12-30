package sample.fixture

import app.cash.turbine.test
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Test

private data class UserDto(val name: String?)
private data class User(val name: String)
private class UserMapper {
    fun map(input: UserDto) = User(input.name ?: "Unknown")
}

private class Repository(private val map: (UserDto) -> User) {
    fun load(input: UserDto) = map(input)
}

private enum class Event { Save }
private sealed interface Effect {
    data class OpenReceipt(val id: String) : Effect
}

private class ReceiptModel(private val save: suspend () -> String) {
    private val events = MutableSharedFlow<Effect>()
    val effects = events.asSharedFlow()
    suspend fun onEvent(event: Event) {
        when (event) {
            Event.Save -> events.emit(Effect.OpenReceipt(save()))
        }
    }
}

private fun createViewModelWithSuccessfulSave(id: String) = ReceiptModel { id }

class BehaviorTest {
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

    @Test
    fun repositoryReturnsSuppliedMapping() {
        // Arrange
        val expected = User("Provided")
        val repository = Repository { expected }

        // Act
        val actual = repository.load(UserDto(null))

        // Assert
        assertEquals(expected, actual)
    }
}
