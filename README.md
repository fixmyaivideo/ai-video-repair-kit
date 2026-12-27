# AI Video Repair Kit

Find out what is broken in your AI video, then fix it: the first 30 seconds, and the robot voice.

| Folder | What it is |
|---|---|
| `prompts/` | The prompts from the videos, ready to paste |
| `skills/video-opening-repair/` | A Claude skill that does the whole check |

## Which prompt belongs to which video

**I Fixed an AI Voice Without Changing the Voice** (robotic AI voice)

| Step | File |
|---|---|
| 1. Find the fault | `prompts/voice-prompt-1-find-the-fault.md` |
| 2. Rewrite it to be heard | `prompts/voice-prompt-2-rewrite-it-to-be-heard.md` |
| 3. Ask for a script, not an article | `prompts/voice-prompt-3-ask-for-a-script.md` |
| 4. Direct the voice with a situation | `prompts/voice-prompt-4-direct-it-with-a-situation.md` |

**I Fixed an AI Video Nobody Watched Using Claude** (viewers leave early)

| Step | File |
|---|---|
| 1. Find the faults | `prompts/claude-prompt-1-find-the-faults.md` |
| 2. Rewrite the opening | `prompts/claude-prompt-2-rewrite-the-opening.md` |
| 3. Fix the boring minute | `prompts/claude-prompt-3-fix-the-boring-minute.md` |
| 4. Pay back the title's promise | `prompts/claude-prompt-4-pay-back-the-promise.md` |
| Extra. Animate a still picture | `prompts/flow-prompt-animate-a-still.md` |

## Quick start: a robotic voice
Paste `prompts/voice-prompt-1-find-the-fault.md` into Claude with your script under it. Then use prompt 2 to rewrite it.

## Quick start: a weak opening (no install)
1. Download your subtitles from YouTube Studio as .srt.
2. Open `prompts/claude-prompt-1-find-the-faults.md` and paste the prompt into Claude with the file.
3. Then use `prompts/claude-prompt-2-rewrite-the-opening.md`.

## Measure it yourself (needs Python 3)
```
python skills/video-opening-repair/scripts/check_srt.py my.srt --title "My video title"
```
It runs on your computer and uploads nothing.

This kit does not promise views. It shows you what to test.

Free to use, change and share. From the YouTube channel Fix My AI Video (@FixMyAIVideo).
