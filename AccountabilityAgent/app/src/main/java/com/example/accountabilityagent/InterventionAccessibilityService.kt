package com.example.accountabilityagent

import android.accessibilityservice.AccessibilityService
import android.view.accessibility.AccessibilityEvent
import android.util.Log

class InterventionAccessibilityService : AccessibilityService() {

    private val TAG = "InterventionService"
    // Hardcoded target for now
    private val TARGET_PACKAGES = setOf("com.instagram.android", "com.google.android.youtube", "com.zhiliaoapp.musically")

    private var overlayManager: OverlayWindowManager? = null

    override fun onServiceConnected() {
        super.onServiceConnected()
        Log.d(TAG, "Service connected.")
        overlayManager = OverlayWindowManager(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null) return

        if (event.eventType == AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) {
            val packageName = event.packageName?.toString() ?: return
            
            if (TARGET_PACKAGES.contains(packageName)) {
                Log.d(TAG, "Target package detected: $packageName")
                overlayManager?.showOverlay()
            }
        }
    }

    override fun onInterrupt() {
        Log.d(TAG, "Service interrupted.")
    }
}
