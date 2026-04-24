package com.frictionshield.accessibility

import android.accessibilityservice.AccessibilityService
import android.view.accessibility.AccessibilityEvent
import com.frictionshield.overlay.FrictionOverlayController

class FrictionAccessibilityService : AccessibilityService() {

    private val sessionStartByPackage = mutableMapOf<String, Long>()
    private lateinit var overlayController: FrictionOverlayController

    override fun onServiceConnected() {
        super.onServiceConnected()
        overlayController = FrictionOverlayController(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        val packageName = event?.packageName?.toString() ?: return
        if (!isTrackedPackage(packageName)) {
            return
        }

        val now = System.currentTimeMillis()
        val start = sessionStartByPackage.getOrPut(packageName) { now }
        val elapsedMinutes = (now - start) / 1000 / 60

        when {
            elapsedMinutes >= 20 -> overlayController.showHardFriction(packageName, elapsedMinutes)
            elapsedMinutes >= 10 -> overlayController.showSoftFriction(packageName, elapsedMinutes)
        }
    }

    override fun onInterrupt() {
        // No-op for MVP.
    }

    private fun isTrackedPackage(packageName: String): Boolean {
        return packageName in setOf(
            "com.instagram.android",
            "com.google.android.youtube",
            "com.facebook.katana"
        )
    }
}
