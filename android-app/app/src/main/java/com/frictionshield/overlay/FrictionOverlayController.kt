package com.frictionshield.overlay

import android.content.Context
import android.widget.Toast

class FrictionOverlayController(private val context: Context) {

    fun showSoftFriction(appName: String, elapsedMinutes: Long) {
        Toast.makeText(
            context,
            "You have been scrolling $appName for $elapsedMinutes minutes.",
            Toast.LENGTH_LONG
        ).show()
    }

    fun showHardFriction(appName: String, elapsedMinutes: Long) {
        Toast.makeText(
            context,
            "Pause: $appName usage reached $elapsedMinutes minutes.",
            Toast.LENGTH_LONG
        ).show()
    }
}
