package com.example.screentime

import com.google.firebase.firestore.FirebaseFirestore

class FirebaseSyncManager {
    private val firestore = FirebaseFirestore.getInstance()

    fun uploadUsageLog(childId: String, payload: Map<String, Any>) {
        firestore.collection("screen_logs")
            .document(childId)
            .collection("events")
            .add(payload)
    }
}
