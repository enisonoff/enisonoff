# Video rules (everything Elena has asked for, in one place)

Add to this file whenever she gives a note that applies beyond one video.

## Process
- Plan, then storyboard, then render. Never render before she says go; if she says "wait" or "storyboard first", stop.
- Re-storyboard after notes. A low-quality preview before the full render is welcome.
- Check every render for flashes and sync before sending (edit-video skill, `check_render.py`).
- Don't cut her words unless she asks.
- Joins should be snappy: trim dead air and breaths at every cut to ~0.04 s lead / 0.07 s tail (clean-cut `trim_edges`). Cut redundant lines that restate the previous one.
- Cold open: if her best line moves to the top as the hook, don't play it again at the end. End on the line before it.

## Frame and placement
- Safe zone: nothing important above y≈250 or below y≈1560 (of 1920).
- Never cover her face. Graphics go in the wall space above her head or to the side with more room; check which side has more wall in that shot.
- Photos can tuck *just* behind her head for dimension (her hair over the photo edge), not deep behind it.
- Center text on everything (posters, Venn names, chart titles).
- Photos straight, no frames or white outlines. No white cards behind text on her shot.

## Style that worked (Jensen winners & losers, Nov 2026)
- On-camera posters: Instrument Serif italic lead-in + tall Anton caps in blue (#1646FF), tight line spacing, centered, words revealing one at a time with a blur-in (like @nextbysophie and @romina.aminian reels).
- Full-screen cutaways on a light dot-grid "whiteboard" (like @poojaduttttt) for the Venn, charts, headline clippings and timelines. Captions there are black with a lime (#D4F542) highlight; on her shot they're white with one yellow word.
- People as centered face bubbles (whole face, hair to chin), companies as logos, groups as icons (lawyers = scales of justice).
- Charts: one simple XY chart with labeled lines beats bars for comparisons; label dates on records.
- Headline clippings: outlet + date, lime highlight on 1-3 key words, always a sourced headline.
- Humor beats she liked: the clone pile-up, Jensen on a billion-dollar bill, "this is fine" next to Kress, the Truth Social post full screen.

## Style that worked (SpaceX chip loan)
- Full-frame cutaways inspired by Cleo Abrams: a space render the camera races across following a beam of light; a chatbot question that becomes a ball of energy flying to a space data center; a GPU rack that builds until "$44B" pops on top.
- No white cards, no logos-on-cards, no push-in/zoom transitions, no Starship drawing.

## House style (from Dec 2026): Interval news look
- Title: left-aligned white Inter Tight 500, tight tracking, 2 lines + smaller 2-line subtitle. No box, no shadow, no color.
- Captions (from outage v6, after @danimrodriguez's reel): sentence case, white, NO outline, soft drop shadow, Inter Tight 700 at 74 px with tight tracking, short phrases (up to ~6 words, 1-2 balanced lines, no one-word leftovers) that pop in whole over 4 frames on her voice. Chest height on her footage, straddling the divider on split screens. Replaces the earlier per-word Classic bounce (uneven mid-bounce, outline looked like a template).
- Graphics = evidence: full-width screenshots of the real source article, phone screen recordings of the real list/page. Ask Elena for screenshots or record them; never mock up an article.
- Filming: darker room, one warm lamp, mic in frame if possible, centered, eye level. Avoid late-night bed shots.
- Her addition: one dry line per beat, max.

- Push-ins: quick 10-15% punch-in cuts on her face for emphasis lines only (thesis, dry beat, proof, button). Never as zoom transitions into graphics.

- Emphasis words are lowercase (never all caps). Approved combo (outage video, Nov 2026): **Anton lowercase** for the big word + a soft rounded secondary line (she likes **Softedge** from Edits; no public file, so we use **Dosis 500** as the stand-in; Great Vibes script was the earlier pick) tucked above-left (white) and optionally below-right (red). Palette red (232,40,44) / white only. Big words sit BEHIND her (rembg mask, MinFilter(7)+blur(3) to kill halos), never over her face. Every line fits 960 px wide; script on footage gets a soft dark shadow.
- Film grade on all her footage: background desaturated 35% and only slightly darkened (12%) via the mask; the grade mask is eroded (MinFilter 15) and blurred wide (30) so no light ring shows on the wall behind her head (she noticed it at 35%), contrast 1.15, teal shadows + warm mids, matte blacks (0.045 + 0.93a), soft highlight glow, vignette, light grain. Code: `film_grade()` in the outage style script.
- Cards: near-black grain background, same Anton + script combo. Split screens: panel on top, her (graded) on the bottom, thin red divider, subtitles just above the divider.
- Text snaps on, each line landing on the word as she says it: 4 frames (0.13 s), scale 0.8 -> 1.06 -> 1.0, 24 px rise, starts ~1.5 frames early. Every line has a soft drop shadow (3,7 px offset, blur 9, 60% black). Kinetic text is 25% bigger than the Nov 27 storyboard, except words behind her head, which stay frame-width (bigger just hid more of the word). Secondary lines on her footage are white, not red (red got lost on her hair).
- Pacing: pauses at cuts 0.08 s (maxgap) and joins trimmed to 0.032 s lead / 0.056 s tail (her note: 20% tighter than 0.10 / 0.04 / 0.07).
- Lists of news events: show the actual headlines as clippings (off-white paper, Libre Baskerville bold, outlet + date in small caps, 1-3 key words on a red bar), one jumping on per item. Every headline must be sourced.
- Grade her footage: darken/desaturate the wall, warm skin, contrast, vignette, grain. Black grain cards for thesis lines and lists.

## Title cards (older)
- Default: zauey style. Big lowercase white sans (Inter 800), 2 lines, small "(in 3 minutes)" under it, low on her chest, no box. She didn't like the neon panel or the copper torn-paper version. It is burned in from the very first frame and stays on through the whole opening (~4 s), across her shot and any B-roll, with no animation (like zauey's "why is the internet breaking?"). Lowercase except numbers like 1M; fits inside the side margins.

## Brand
- Her logo blue is #1803BB (deep royal blue, white "on/offline" type). Use it for title cards and headline accents so videos read as hers in the grid.

## Sound
- Subtle clicks only, varied, well under her voice. No whooshes. Nothing on cuts back to her.

## Things she didn't like
- Busy edits (too many graphics); graphics that just restate her words, including a full-screen text card of her key line (cut from the AI lenders video).
- Plain sans lead-ins ("not stylish"); outlines on text; serif headlines on the carousel.
- Flashes of her face between two graphics; audio drifting out of sync.
- Moodboard-style extras piled together (torn copper paper, retro TV bezels, fluted glass, stat-row meters): too busy. Keep cutaways to one idea, a soft background, white type.
- "For you" advice endings in scripts.

## Fonts for the next video
Try the CapCut-style trio: Gloock caps + Great Vibes script + DM Mono small line (Google Fonts). Show 2 frames on her footage before using it.

- Words behind her head sit just above the highest point of her head in that beat (auto-placed from the cutout, tucked ~25 px into her hair); she couldn't read "all sides" / "dark ages" when her head covered the middle.
- A push-in must end exactly on a cut. Ending it a few frames after the cut flashes the new shot zoomed in ("weird frame" at "if a hacker is saying that").
- When a line has a B-roll picture, put its words on the picture, not on her and then the picture (pennywise on the sewer drain).
- Numbers that change should move: 948 rolls down to 61 and turns red, rather than two static labels.
- Explanations need a literal visual of the analogy (a list of broken locks with a PUBLIC stamp beat a dark hallway, which she found confusing).
- End beat stays on her face with the final words behind her, not on a black card.
- When her own captions are already burned in, keep the pass light (graphics above her head or in a split, never over her captions) and switch the accent color from red to her caption yellow (251,252,18) so it matches (SpaceX data centers video, Nov 2026).
- Burned-in hook text: two lines max.
- Keep ~110 px of space between text and the frame edges (text max ~860 px wide).
- Split-screen panels show one idea at a time: replace, don't stack (1 satellite = 1 rack, then 2,000 satellites = 1 data center).
- Timelines run horizontal, in the Jensen style: dotted spine, a node per date that lights up as she says it, year above, value below.
- A full night sky behind her looked strange. Any background swap is a subtle see-through layer (~40%) over her room, never a full replacement.
- When the topic suits it (space), panel backgrounds are dark navy night sky with very faint stars instead of black grain.
- Accent color: white, with hierarchy from size and weight. She found yellow numbers cheesy, and her references (zauey, Interval, Erin Meryl, Bloomberg) are almost all white. Color only as a rare single word. Approved fix (SpaceX video): mostly white, ONE key number/word per moment in a soft accent (ice blue 150,190,255 for space topics), and small lines in Instrument Serif italic for type contrast. She also liked the idea of her brand blue #1803BB as a box behind white text as a brand option.
- Comparisons: state the small unit big ("1 satellite = 1 rack"), then shrink it up and land the big unit underneath ("1 data center / = 2,000 racks") so the contrast is the motion.
- Timelines can travel: the current date sits in the middle; on each new date the line draws right and everything glides left; past dates dim; stars drift slower (parallax).
- Overlays behind her (night sky etc.): let the overlay reach ~10 px inside her cutout edge (mask eroded with MinFilter 21 + blur 6), so the bright wall rim around her hair gets covered too. Pasting her back over the overlay leaves a white outline (SpaceX video).
- Instagram safe zone: nothing in the top ~220 px (of 1920) or under the bottom UI. When her head is too close to the top for words behind it, put them in front on her chest instead (SpaceX "launched: 0").
- Split screens: her footage fills the full width of the bottom half. No side padding, no divider line.
- When a B-roll photo cuts in during a split, drop the panel and slide the panel text down over the full-screen photo.
- Drawn diagrams should move all the time: drift and bob, travelling data pulses, flicker and glints. Static diagrams read as clip art.
- Overlays stay off furniture that flickers in and out of her cutout (the couch): limit the overlay to the wall above her shoulders.
- Never show a made-up number, even mid-animation. Spinning digits are smeared so they can't be read, then land on "???".
- Explainer look she is exploring (P = NP, Nov 30, after @kaye.creatives): full-screen cuts into a "paper world" (off-white paper with grain, near-black ink, one brick red), flat two-tone drawings with riso speckle, small red label tags, condensed lowercase type left-aligned, captions in ink on paper. She is shown as a pinned photo card on intro/outro. Whip-blur in/out.
- "Make it look like a graphic designer made it" (P = NP, Nov 30) meant: a grid with 90 px margins; a header kicker in mono plus a figure number ("FIG. 03 / 09"); hairline rules; a source line in the footer; serif display headlines (Instrument Serif) with ONE red italic word; thin line-art diagrams (floor plans, outlined puzzle grids, padlocks) with mono annotations and leader lines; small data charts (time to solve vs check) instead of cartoons; quiet fade-and-rise motion instead of bouncy snaps; muted brick red. Chunky flat cartoons read as cheap.
- She does not like appearing as a pinned photo card. Keep her full screen or in a split (her in the bottom half).
- No presentation chrome: no header kicker, "FIG. 03 / 09" numbers, top/bottom rules or footer source line on graphics (she said it looked like a slide deck). Sources go in the post caption instead.
- Legibility and momentum (P = NP): the serif headlines were too thin on a phone. Now they are 20% bigger with a faint stroke for weight, labels and captions are a size up, and long lines wrap rather than run to the edge. Every graphic element starts within 0.1 s of the word it shows and snaps on in 3 frames (rise plus a tiny overshoot), not a slow fade.
- Definitions and formulas can be handwritten on lined notebook paper (blue rules, red margin, punched holes; Caveat in navy pen, key phrase in red pen with a loop around it), written on left to right in time with her words. She asked for it to look "scrappier", like someone writing it out.
- Graphics only show what she says (plus a short accuracy flag like "not yet verified"). Extra detail she never mentions on camera (Valiant, "credited to Claude", "same day") confuses viewers (P = NP, Nov 30).
- Variety: alternate photo stills, notebook handwriting, line diagrams, data bars, icon rows and splits so no two graphics in a row look alike. Numbers become pictures where possible (91 as a 7×13 dot grid that scatters "backwards", 47 years as tally marks, universe vs key as bars).
- Tally marks for "47 years" confused her. For a duration, use a big counter rolling up to the number with the unit beside it.
- No invert flash on graphic entries: on light paper it shows as 2–3 black frames that look like a glitch ("extra frame"). Whip blur only. In splits, frame her with the face centered in the bottom half (crop y 390–1350 on this footage); captions below her chin.
- No stray frames of her between back-to-back graphics: if one graphic ends less than 0.6 s before the next, hold it until the next starts (_close_gaps in the P = NP render).
- Final word protection: when the cut ends on her last line, keep the tail long enough for trailing sibilants (the "st" in "at least" sits below -42 dB). Check the high-frequency energy at the very end before rendering.

## Openings (her rule, Nov 30, after the P = NP video did well)
- Never open on a split screen. The first frame is always her, full screen.
- Burned-in provocative title on the opening, Zauey-style, acting as the video's title: on screen from frame 1 through the hook (~3-4 s), two lines max, inside the side margins and Instagram's safe zone, no animation. Graphics and splits only come after the hook.
- Push-ins on footage with her burned-in captions: the crop is computed so the whole caption band stays inside the frame with margin (CAP_BAND clamp in the encryption-rumor ev.py). Never zoom a caption off the sides or bottom.
- Font combo her audience responded to (outage video): big words in lowercase Anton, small lines in Dosis (Softedge stand-in), acronyms stay uppercase (AI, RSA, ML-KEM). Use it on paper cutaways too. Impact words go creatively around/behind her head on the punch beats, two lines max (small + big); a third line ends up on her forehead.
- Top safe zone is stricter than 220 px for her: keep all text below ~330 px. Paper cutaways are shifted down 110 px; head words fit between y 340 and 70 px into her hair, with the small line tucked over the big word top-left.

## Burned-in title (her rule, Dec 1; supersedes the zauey chest-title notes above)
- When she asks for burned-in text, it is an official-looking title ABOVE her head, not on her chest: white editorial serif (Instrument Serif-style, condensed and tight), sentence case, two centered lines, large (about 70-80% of frame width per line), soft shadow, no box, no animation.
- Placement: in the empty space between the top of frame and her hair (about y 270-480 of 1920), still clear of Instagram's top icons.
- Reads like a headline with a number where it fits: "Wall Street bought / Anthropic's rumor, +16%". Reference: context/title-reference.png.
- She often adds this title herself in Edits; only burn one in when she asks.

## Early source flash (her idea, Dec 1, smart-glasses video)
- When most of a script comes from one article, flash that article's headline early, right after the hook (about 4-7 s), for 1.5-2.5 s. It tells viewers the story is reported and sourced before the first claim lands.
- Use her screenshot of the headline as-is (outlet, byline, date visible), full width above her head, snapping on and off with her words. Then the specific evidence cards follow (e.g. the DEF CON post).

## Smart-glasses storyboard notes (Dec 1)
- Legibility: small lines on paper were hard to read. Use Dosis 800 (not 600) and bump small lines ~25% (kickers ~50 px, sub-lines 60+ px). No thin mono labels.
- Show the product, don't draw it: when the story is about a device, use footage of the actual device (ask her for a clip) instead of line-art diagrams.
- Show, don't tell: a line like "AI and style" becomes a pile of celebrity photos wearing the product, not words on screen.
- Reddit/social evidence: show the screenshot alone so the source is obvious, on a dark background so it blends. No extra stamps or quotes on top.
- Fonts (Dec 1, after storyboard v3): Dosis read as inky. Small lines are now Inter Tight 600, the red emphasis line is Inter Tight 700 in red (she tried Instrument Serif italic and found it too fancy), Anton only for big words and numbers. No stroke on any text.
- Margins: no text may run past the 90 px side margins, including the small lines around her head. Shrink to fit; never let a line touch the edge.
- Backgrounds (Dec 1): every paper and dark cutaway gets the subtle bullet-journal dot grid from the Jensen Venn video (36 px pitch, 4 px dots; light grey on paper, barely-there grey on dark). Code: edit-video/reference/optD.py dotgrid().
- APPROVED font set (Dec 2, smart-glasses storyboard v6; she loves it, use it by default on cutaways): Anton lowercase for big words and numbers; Inter Tight 600 for small lines (ink on paper, warm white on dark/footage); Inter Tight 700 in red for the one emphasis line; Inter Tight 700 caps for small red kickers ("WIRED · NOV 29"). No serif italic, no Dosis, no stroke. Code: .claude/skills/house-style/reference/glasses_fonts_v6.py (font block at the top, with glasses_head.py).
- Screen recordings of posts (Dec 2): cut out every replay / "Suggested videos" end screen and the fade into it. Use only clean play-through frames; if the middle goes dark, jump to the next clear moment.
- Spoken comparisons get the object: "like you're returning 3D glasses" → red/cyan paper 3D glasses snap in on the words.
- Photo piles (Dec 2): no name labels on the photos; the pictures carry it.
- Drawn props should look like the object (3D glasses: cardboard frame with shading, see-through red/cyan lenses, gloss, folded arms, soft shadow), not flat icons.
- Device "only warning" beats: use a photo where the LED is visible, circle the LED, push in toward it on the punchline.
- Company ads (Dec 2): use a company's own ad footage where she quotes the company's pitch ("Meta says the glasses help..."), labelled "META'S OWN AD", ending on the ad's own tagline ("The future is for everyone."). Not as illustration for criticism. Cut player overlays, progress bars and the logo end card.
- Lawsuit numbers: she rejected both the bare dollar figure and a numbered explainer card. Show the reporting itself: retype the article paragraph (WIRED, not an AI answer) in a dark-mode card in the approved sans, small 'SOURCE: WIRED' note under it, red underlines sweeping under the phrases she says. She likes dark mode for these.
- Head words carry only the punch: 'creep / or farsighted?', not the whole sentence (her captions already say it).
- "Small light near the lens" (Dec 2): zoom straight into the LED on the product photo and hold; don't cut to her own cropped insert of the same thing.
- Small fixes after a final render: re-render only the changed seconds and splice (house-style/reference/splice.py pattern: seek with -ss before -i, never trim after fps).
- Product shots on paper (Dec 2): her studio photo on white goes under its label, multiplied into the paper so the white background disappears (Google Glass under 'google glass').
- Hook sign (Dec 2): a drawn no-glasses warning sign (white disc, black frames, red ring + slash) slams on beside her head on 'banned', tucked behind her hair, no label. Product photos she sends stay photos; only draw what she asks to be drawn.

## Standing rules from the smart-glasses video (Dec 2)
- **Clean screenshot edges:** crop every headline screenshot tight. No thin strip of white (or any other color) along an edge, like the sliver under the NYT headline card. Before a render, zoom into each card's four edges and re-crop if anything shows.
- **Never repeat a graphic or animation** in the same video, even with a different line under it. (The LED photo + zoom ran twice: "small light" at 0:44 and "not enough warning" at 0:56.) Each beat gets its own visual; if a later line calls back to an earlier one, stay on her face or use something new.

## Encryption / "is it so over" video (Dec 4)
- Accent: she tried BLUE (64,140,255) on Dec 4, then switched back to RED (232,40,44) the same day. Red stays the default; fonts stay the approved set (Anton big, Inter Tight small), dark dotted cutaways.
- Every graphic and animation snaps on with her voice (starts ~1.5 frames before the word). Check each beat's timestamp against the transcript.
- Real footage wherever it exists. When I don't have it, list exactly what to get (what, where from) and she sources it; placeholders only in storyboards.
- Her head sat high in this take, so the hook word went on her chest in front (house-style framing note) instead of behind her head.
- Dec 4 notes on the encryption storyboard ("graphics feel unimpressive"):
  - No plain text tables or quote boxes. Show the thing: a phone that fills with her examples then scrambles; recognisable fake screens (bank login, update sheet, BTC send) stamped FAKE.
  - Abstract beats ("is it a threat or not?", "a few rooms know") get a pop-culture reaction or movie clip she sources (Costanza confused, Monsters, Inc. door).
  - Stocks: a chaotic chart, lines crashing/rocketing with names around them, screen shake on each hit, everything on her words. It doesn't need to be the literal chart.
  - Quotes from a person: show their actual post and zoom into the words.
  - Product photos get a push-in (full-bleed when the photo is portrait and sharp enough).
  - Logos sit straight on a light background, no white chips; captions on light scenes go dark.
