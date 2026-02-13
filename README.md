# AI-Based Responsible Screen-Time Management System

This repository contains a complete multi-component starter implementation for a context-aware multimodal screen-time safety system.

## Folder Structure

```
screen-time-ai-system/
├── android-child-app/
├── backend-ai-server/
├── react-parent-dashboard/
└── documentation/
```

## Components

### 1) Android Child App (`android-child-app/`)
- Tracks foreground app usage using `UsageStatsManager`.
- Stores usage records and syncs logs to Firebase Firestore.
- Key files:
  - `UsageTrackerService.kt`
  - `UsageRepository.kt`
  - `FirebaseSyncManager.kt`

### 2) AI Backend Server (`backend-ai-server/`)
- Flask API endpoint: `POST /analyzeActivity`
- Multimodal signal scoring modules:
  - `bert_text.py` (toxic text)
  - `nsfw_image.py` (image safety)
  - `whisper_audio.py` (audio transcription + moderation)
  - `risk_tree.py` (final risk fusion)
- Returns `safe/unsafe`, risk score, component scores, and alert flag.

Run:

```bash
cd backend-ai-server
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

### 3) Parent Dashboard (`react-parent-dashboard/`)
- React + Vite analytics dashboard
- Weekly screen-time chart
- Risk trend and alert history cards

Run:

```bash
cd react-parent-dashboard
npm install
npm run dev
```

### 4) Documentation (`documentation/`)
- `report.docx` (placeholder)
- `flowchart.png` (placeholder)
- `architecture.png` (placeholder)

## API Contract

### `POST /analyzeActivity`

Example payload:

```json
{
  "text": "sample chat content",
  "image_url": "https://example.com/frame.jpg",
  "audio_url": "./sample.wav",
  "screen_time_minutes": 180,
  "threshold": 0.65
}
```

Example response:

```json
{
  "classification": "unsafe",
  "risk_score": 0.72,
  "components": {
    "text": 0.63,
    "image": 0.81,
    "audio": 0.31,
    "usage": 0.75
  },
  "threshold": 0.65,
  "alert_required": true
}
```

## Next Steps

- Replace placeholder docs/images with actual project report and diagrams.
- Add real Firebase Auth and FCM integrations in Android and dashboard.
- Swap fallback heuristics for production model hosting/inference services.
