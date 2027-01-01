package org.citizen

import android.app.Activity
import android.os.Bundle
import android.widget.*

class MainActivity : Activity() {
    private val knowledge = listOf(
        listOf("parking", "ticket", "penalty") to
            "Toronto parking penalty: request screening within 15 days, or extension + screening after. Online filing only within the window, in person after. Paying any part may end dispute rights.",
        listOf("ei", "sickness") to
            "EI sickness benefits: 55% of average insurable weekly earnings, up to 26 weeks, 600 insured hours, medical certificate INS5140.",
        listOf("phipa", "health records") to
            "PHIPA: request your complete health record and electronic audit trail from the hospital privacy office."
    )

    private fun answer(q: String): String {
        val s = q.lowercase()
        for ((keys, text) in knowledge) if (keys.any { it in s }) return text
        return "I do not know yet. This question goes into the law base queue."
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val layout = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(48, 48, 48, 48) }
        val input = EditText(this).apply { hint = "Ask about Canada: parking ticket, EI sickness..." }
        val out = TextView(this).apply { textSize = 18f }
        val button = Button(this).apply {
            text = "Ask"
            setOnClickListener { out.text = answer(input.text.toString()) }
        }
        layout.addView(input); layout.addView(button); layout.addView(out)
        setContentView(layout)
    }
}
