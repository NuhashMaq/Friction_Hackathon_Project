# Android App Blueprint - Friction Shield

This folder contains implementation stubs for the Android client.

## MVP Responsibilities

- Detect targeted app usage through `AccessibilityService`
- Track continuous session time and trigger friction overlays at 10 and 20 minutes
- Intercept one shopping flow with a 3-question prompt
- Capture screenshot every 5 minutes only after explicit user consent
- Sync event metadata to backend API

## Suggested Next Build Order

1. Implement onboarding + consent flow in Compose
2. Register and test `FrictionAccessibilityService`
3. Build overlay UI and escalation states
4. Add WorkManager job for periodic capture
5. Integrate Retrofit auth and events APIs

## Permissions To Configure

- Accessibility Service
- Display over other apps
- Notification permission (for reminders)
- MediaProjection consent flow for capture
