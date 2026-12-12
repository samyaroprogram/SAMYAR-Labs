import java.io.File

private val file = File(System.getProperty("user.home"), ".samyar-notes.json")
private fun escape(s: String) = s.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\r", "\\r")
private fun load(): MutableList<String> {
    if (!file.exists()) return mutableListOf()
    val text = file.readText()
    val regex = Regex("\"((?:\\\\.|[^\"\\\\])*)\"")
    return regex.findAll(text).map { it.groupValues[1].replace("\\n", "\n").replace("\\\"", "\"").replace("\\\\", "\\") }.toMutableList()
}
private fun save(notes: List<String>) { file.writeText(notes.joinToString(prefix="[\n", postfix="\n]\n", separator=",\n") { "  \"${escape(it)}\"" }) }
fun main() {
    val notes = load()
    println("SAMYAR Local Notes · ${file.absolutePath}")
    while (true) {
        print("\n1 List  2 Add  3 Delete  4 Exit\n> ")
        when (readLine()?.trim()) {
            "1" -> if (notes.isEmpty()) println("No notes yet.") else notes.forEachIndexed { i, n -> println("${i+1}. $n") }
            "2" -> { print("Note text: "); val value=readLine()?.trim().orEmpty(); if(value.isNotEmpty()){notes.add(value);save(notes);println("Saved.")}else println("Empty note skipped.") }
            "3" -> { print("Note number: "); val i=(readLine()?.toIntOrNull() ?: 0)-1; if(i in notes.indices){notes.removeAt(i);save(notes);println("Deleted.")}else println("Invalid note number.") }
            "4", null -> return
            else -> println("Choose 1, 2, 3, or 4.")
        }
    }
}
