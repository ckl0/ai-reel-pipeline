# AI Reel Pipeline

Code behind [@ck.builds.ai](https://www.instagram.com/ck.builds.ai) — faceless Hinglish AI explainer reels, built programmatically instead of edited by hand.

## How it works
- Each `build_*.py` script renders one 1080x1920 reel: animated scenes, kinetic captions, safe zones for Instagram UI, hook in the first 2 seconds
- Python + Pillow for frames, FFmpeg for assembly, Piper TTS for Hindi voiceover, faster-whisper for caption timing
- A consistent robot mascot (cream body, orange-ball antenna) carries the animated-metaphor stories
- Same videos ship as YouTube Shorts on [@ckbuildsai](https://youtube.com/@ckbuildsai)

## Highlights
- `build_pilot_chatbot_agent_v2.py` — Chatbot vs AI Agent, dukandaar-vs-helper metaphor
- `build_flat_se_real.py` — same scene upgraded in 6 steps: depth, shadow, easing, counter, sound sync, grade
- `build_v7.py` — dynamic workflow reel template

## By
Chaitanya Kamble — [ckl0.github.io](https://ckl0.github.io)
