package demo

/**
 * The outcome of parsing a list of strings into integers.
 *
 * Carrying the invalid positions alongside the valid values lets callers
 * distinguish "all values parsed" from a partial failure, instead of having
 * to guess from an empty or short list.
 */
data class ParseResult(val values: List<Int>, val invalid: List<Int>)

/**
 * Converts each string in [input] into an integer.
 *
 * Blank or malformed entries are collected in [ParseResult.invalid] by their
 * original index rather than aborting the whole parse.
 */
fun parseIntegers(input: List<String>): ParseResult {
    val values = mutableListOf<Int>()
    val invalid = mutableListOf<Int>()

    input.forEachIndexed { index, raw ->
        val parsed = raw.trim().toIntOrNull()
        if (parsed != null) {
            values.add(parsed)
        } else {
            invalid.add(index)
        }
    }

    return ParseResult(values, invalid)
}
