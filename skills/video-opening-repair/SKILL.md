---
name: video-opening-repair
description: Finds what is broken in the first 30 seconds of a YouTube video and rewrites the opening without inventing anything. Use when someone shares subtitles (.srt), a title or retention numbers and asks why viewers leave, or wants a better hook or intro.
---

# Video opening repair

## Ask for
- The subtitle file (.srt) and the exact title.
- Retention points from YouTube Studio, if they have them. Work without them if not, and say so.

## Steps
1. Run `python scripts/check_srt.py FILE.srt --title "TITLE" --retention "0:10=72,0:31=36"`. Leave out what you don't have.
2. Report at most three faults. Quote the line and give the timestamp for each. Look for:
   - nobody speaking at the start
   - the title's promise arriving late, or never
   - a line that tells viewers to stop caring (disclaimers, channel intros, rules)
3. Rewrite the opening:
   - The title's promise is in the first sentence.
   - Change only the order and the wording. Every fact must already be in the video.
   - Next to each new line, name the timestamp of the old line or shot it comes from.
4. List the shots to reuse. If one is missing, write one Flow prompt for it.
5. Say how to test it. Never promise more views.

## Be honest
- Small samples prove little. Say how many views the numbers come from.
- A drop at a line does not prove that the line caused it.
- If a fact or safety disclaimer is moved, keep it visible on screen. Never delete it.
