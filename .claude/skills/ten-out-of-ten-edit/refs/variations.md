# Bonus. Variations for Instagram trial reels

Instagram is a lottery: great videos flop and average ones pop. Volume beats luck, so the only thing better than one
10/10 video is several versions of it. **Trial reels** (an Instagram feature for professional accounts) show a reel to
non-followers first, so you can test versions without spamming your followers. Check Instagram's current rules in the app;
the feature and its limits change.

Only start after the user has approved the edit. **Never post anything without the user's yes.** This skill makes the
files and a plan; the user posts (or approves each post if they use a posting tool).

## 1. Make the versions
Change things that change the **picture** across the whole video, not just a label. Good levers, roughly in order of
how different they make it look:
1. **A different edit or layout**: camera on top vs bottom, full-frame face vs split, a different art style from MY-STYLE's alternates.
2. **Light vs dark** background and palette.
3. **A different hook**: a different spoken first line if the user recorded alternates (best), plus new hook text and a new first 3 s of picture.
4. **A different backing track.**
Small changes (speed, a filter, caption colour, a new hook text only) usually **don't** count as different.

Build each version from the same project with a variable (style, theme, layout, hook), render to `variations/v01-<what>.mp4`.
Keep sound rules and the review checklist for each (a quick single-round check is enough if only the skin changed).

## 2. Check they don't look too alike
Instagram flags near-duplicates mainly by the **picture** across the whole reel ("looks like something you've shared before"),
and that limits reach. Compare every pair, and each version against anything already posted from the same take:
```
python3 scripts/picture_similarity.py variations/*.mp4 posted/*.mp4
```
It samples frames at 1 fps, compares small grayscale thumbnails over the whole runtime, and prints a percentage per pair.
Rough guide from experience (not Instagram's real algorithm): **under ~60 % is safer, over ~85 % is likely flagged**. If two
versions are too close, change the layout or style of one, not its colour.

## 3. Posting plan (for the user to run)
- Post the version you expect to win first. Post the rest as trial reels spaced out (for example 15-60 minutes apart,
  not all at once), and watch for Instagram's duplicate warning.
- After 24-72 h, compare views, average watch time, shares and saves. Move the winner to the main feed (Instagram lets you
  share a trial reel to followers), and cross-post the winner to YouTube Shorts and TikTok (remove the Instagram watermark;
  export the clean file).
- Your main feed only gets winners, and you get many more chances at one taking off.
- Write what won (and what flopped) into MY-STYLE.md's notes so the next edit leans that way.
