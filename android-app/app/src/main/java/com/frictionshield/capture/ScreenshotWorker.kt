package com.frictionshield.capture

import android.content.Context
import androidx.work.CoroutineWorker
import androidx.work.WorkerParameters

class ScreenshotWorker(
    appContext: Context,
    workerParams: WorkerParameters
) : CoroutineWorker(appContext, workerParams) {

    override suspend fun doWork(): Result {
        // MediaProjection capture flow must be initiated from explicit user consent.
        // For MVP, this worker is the scheduling entry point.
        return Result.success()
    }
}
