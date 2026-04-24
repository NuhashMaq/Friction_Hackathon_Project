package com.frictionshield.data

data class FrictionEvent(
    val eventType: String,
    val appName: String,
    val frictionLevel: Int,
    val userResponse: String,
    val timestampIso: String
)
