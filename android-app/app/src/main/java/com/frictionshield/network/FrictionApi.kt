package com.frictionshield.network

import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST

interface FrictionApi {

    @POST("/api/v1/events")
    suspend fun logEvent(@Body payload: Map<String, Any>)

    @GET("/api/v1/report")
    suspend fun getReport(): Map<String, Any>
}
