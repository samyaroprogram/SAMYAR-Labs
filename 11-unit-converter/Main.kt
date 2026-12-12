import kotlin.math.abs

object Converter {
    private val length = mapOf("m" to 1.0, "km" to 1000.0, "cm" to 0.01, "mm" to 0.001)
    private val mass = mapOf("kg" to 1.0, "g" to 0.001, "lb" to 0.45359237)

    fun convert(value: Double, from: String, to: String): Double {
        val a = from.lowercase(); val b = to.lowercase()
        if (a in length && b in length) return value * length.getValue(a) / length.getValue(b)
        if (a in mass && b in mass) return value * mass.getValue(a) / mass.getValue(b)
        val celsius = when (a) { "c" -> value; "f" -> (value - 32.0) * 5.0 / 9.0; "k" -> value - 273.15; else -> null }
        if (celsius != null) return when (b) { "c" -> celsius; "f" -> celsius * 9.0 / 5.0 + 32.0; "k" -> celsius + 273.15; else -> throw IllegalArgumentException("Incompatible units: $from to $to") }
        throw IllegalArgumentException("Unknown or incompatible units: $from to $to")
    }
}

fun main(args: Array<String>) {
    if (args.firstOrNull() == "--test") {
        check(abs(Converter.convert(1.0, "km", "m") - 1000.0) < 1e-9)
        check(abs(Converter.convert(0.0, "c", "f") - 32.0) < 1e-9)
        check(abs(Converter.convert(1.0, "kg", "g") - 1000.0) < 1e-9)
        println("All converter checks passed."); return
    }
    if (args.size != 3) {
        println("Unit Converter\nUsage: kotlin Main.kt <value> <from> <to>\nExamples: kotlin Main.kt 12 km m | kotlin Main.kt 25 c f | kotlin Main.kt 2 kg lb")
        return
    }
    try { val value = args[0].toDouble(); println("${args[0]} ${args[1]} = ${"%.6f".format(Converter.convert(value, args[1], args[2]))} ${args[2]}") }
    catch (e: Exception) { System.err.println(e.message ?: "Conversion failed"); kotlin.system.exitProcess(1) }
}
