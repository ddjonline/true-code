package demo

import kotlin.test.Test
import kotlin.test.assertEquals

class ParseIntegersTest {
    @Test
    fun `parses valid input`() {
        assertEquals(
            ParseResult(listOf(1, 2, 3), emptyList()),
            parseIntegers(listOf("1", "2", "3")),
        )
    }

    @Test
    fun `reports invalid input positions`() {
        assertEquals(
            ParseResult(listOf(7), listOf(1)),
            parseIntegers(listOf("7", "not-a-number")),
        )
    }

    @Test
    fun `handles empty input`() {
        assertEquals(ParseResult(emptyList(), emptyList()), parseIntegers(emptyList()))
    }
}
