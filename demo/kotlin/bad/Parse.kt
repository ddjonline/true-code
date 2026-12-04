package demo

fun parse(s: List<String?>): List<Int> {
    val r = ArrayList<Int>()
    for (x in s) {
        r.add(x!!.toInt())
    }
    return r
}
