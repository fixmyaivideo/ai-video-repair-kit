# AI Video Repair Kit

Find out what is broken in the first 30 seconds of your video, then fix it with Claude.

| Folder | What it is |
|---|---|
| `prompts/` | The prompts from the videos, ready to paste |
| `skills/video-opening-repair/` | A Claude skill that does the whole check |

## Quick start: no install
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
