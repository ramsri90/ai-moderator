package com.example.screentime

data class AppUsageRecord(
    val packageName: String,
    val startTime: Long,
    val durationMs: Long,
)

class UsageRepository {
    private val records = mutableListOf<AppUsageRecord>()

    fun add(record: AppUsageRecord) {
        records += record
    }

    fun totalMinutesToday(): Int = (records.sumOf { it.durationMs } / 60000L).toInt()

    fun snapshot(): List<AppUsageRecord> = records.toList()
}
