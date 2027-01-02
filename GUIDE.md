# Daily scary Shorts: how to make and publish them

Output: three original horror Shorts a day (since 2027-01-02), in ENGLISH, for YouTube AND TikTok (@razyvideo).
Suggested times: 10:00, 16:00 and 20:00 Rome time. The OWNER UPLOADS BY HAND: never publish or schedule, on Metricool or elsewhere. Skip steps 2, 6, 7 and the Post block below (kept only for title and description rules); send the mp4 files instead. The owner speaks Italian: write any message to them in Italian.

## Steps
1. `bash kit/setup.sh` (fonts, voice, speech check; about a minute).
2. Metricool `getScheduledPosts` for today, 00:00-23:59, brand 9217917. A slot is taken if a YouTube or TikTok post sits within 30 minutes of it. Fill only free slots that are still at least 15 minutes away. Never post twice in a slot, never touch posts you did not make.
3. Read `stories/LOG.md` (every story so far) and read `stories/bus-number-nine/` (script.json, story.py, sound.py) for how the ink kit is used. For each free slot, write a new story.
4. Create `stories/<slug>/` with `script.json`, `story.py`, `sound.py`. Preview first, from a scratch copy, with the INK commands below, and LOOK at the picture. Fix, then build.
5. `bash kit/build_ink.sh stories/<slug>` (see INK below; `build.sh` is only for the older stories) -> `/tmp/shorts/<slug>/<slug>.mp4` + `qa.png`. Look at qa.png. Read the timing, voice level and WROTE/HEARD lines.
6. `bash kit/host.sh /tmp/shorts/<slug>/<slug>.mp4 YYYY-MM-DD-HH-<slug>.mp4` prints a public link.
7. Metricool `createScheduledPost` as below. Its answer must show `media` on static.metricool.com and status PENDING.
8. Add a line to `stories/LOG.md`, commit the story folder and the log to `main`, push. (Videos and wavs are git-ignored; only the `media` branch holds videos.)

## Post
One post for both: providers `[{"network":"youtube"},{"network":"tiktok"}]`. `autoPublish` true, `draft` false. `youtubeData`: type `short`, privacy `public`, category `ENTERTAINMENT`, madeForKids false, isAiGeneratedContent true, 5-8 tags. `tiktokData`: privacyOption `PUBLIC_TO_EVERYONE`, title = same title, isAigc true, autoAddMusic false, commercial content flags false.
Title: under 70 characters, a curiosity hook that does not give away the twist, true to the video, no ALL CAPS.
Text (description): one or two sentences plus 3-4 hashtags such as #scarystories #horror #shorts.

## Story rules
- 45-65 seconds, 120-155 spoken words, first person or close third, plain spoken English. Sentence 1 is already strange. The last line is the twist, and it re-reads the opening.
- Fully original. No retold creepypasta, films, books, known characters, real people or real crimes. Never present it as a true event.
- Dread, not gore. No suicide or self-harm, no sexual content, no harm to children, no hate, no instructions for anything dangerous.
- Must differ from EVERY story in the log in premise, place, twist type and main image. The two videos of one day must differ from each other too. YouTube penalises near-identical mass-produced videos, so also change the palette (each story gets its own two or three colours), the shots, the caption placement and the sound palette. Do not re-dress an earlier story.py: draw new places and objects. Vary the narrator across stories: bm_george, bm_lewis, am_michael, am_fenrir, bf_emma, af_heart (INK style: the male ones).

## House style from 2026-12-28: INK (the owner sent a reference video and asked to replicate how it is made)
APPROVED by the owner on 2026-12-28 ("do them this way from now on, with different stories"): every new video uses this style, picture, cutting AND voice. Do not go back to the older look. Working example: `stories/bus-number-nine/` (sample, not posted): copy its method, never its story, characters or drawings. Tools: `kit/ink.py` (drawing, camera, one-word captions, ending glitch), `kit/narrate.py` (voice + word timing + cuts), `kit/inkmix.py`, `kit/heard_ink.py`.
Files: `script.json` (`voice, speed .95, gap .10, shots:[{id,text}]`), `story.py` (one `S_<id>()` per shot returning a `Shot`), `sound.py` (writes `bed.wav`).
Preview: copy the folder to scratch, `python3 kit/narrate.py`, then `PYTHONPATH=<repo>/kit python3 story.py still s.jpg id id ...`. Build: `bash kit/build_ink.sh stories/<slug>` (about 3-4 minutes), in place of `build.sh`.

Measured on the reference (64 s) and what to match:
- Cuts: hard cuts only, no fades. 24-28 pictures a minute (shots + punches), average 2.4 s, range 0.6-4.5 s; a new picture for every phrase, and the cut lands 2 frames before its first word. So 18-26 different drawings for 45-60 s. Lists get rapid cuts (0.6-1.2 s each).
- Picture: comic plate. Thick wobbly black outline, flat muted colour, one hard shadow, pen hatching, cloth patterns, cracks and leaves on the ground. No film grain, no painterly blur. Navy night, dark green, mustard, dull red; one warm yellow light (lamp, window) in nearly every shot. Dark: mean brightness 40-48 of 255. Slight red/blue fringe at the edges, vignette.
- Framing: busy backgrounds (trees, wires, houses, boards, posters), a dark trunk or shoulder in front for depth, figures full length or waist up, then one or two giant faces. Big round white eyes with tiny pupils, too many teeth.
- Movement: the drawing itself stays still. The camera never does: hand-held drift plus slow push-in or sideways slide (1-6 % zoom a second), layers moving at different speeds. Strongest push-in on the face shots.
- Words: ONE word at a time, heavy white italic capitals, black edge, always the same spot in the middle third (we use y=1240 so it does not cover faces; per shot `word_y`).
- Voice: the owner wants SUSPENSE in the voice (faster and flatter was rejected). Default voice: blend `{"am_michael":.6,"bm_lewis":.4}`, `pitch` .95, `speed` about .92, 140-155 words a minute in all, 130-155 words, video 52-65 s. Act every line in script.json: plain facts .97-1.03; creepy lines .80-.90 with `hush` .3-.6 (closer, quieter); a pause of .3-.6 s inside the line right before the word that chills (`"And a coat, [.5] sitting up by itself."`); `gap` .3-.5 before a new beat, .5-.7 before and after the biggest reveal; last line slowest. At most one marked pause in most lines, or it sounds broken. Put commas where the voice should hang.
- Keep the picture cutting while the voice slows: `punch` (word index + `Shot(punch=(zoom,x,y))`) jumps closer on the chilling word in every line over 4 s; `cut_at` makes a picture land on a later word (the mirror shot lands on "he", after "And then...").
- Sound: one held uneasy chord at 200-500 Hz from first to last frame, almost mono, 9-13 dB under the voice. No melody, no jump-scare hits, at most one story sound (a bell, a knock). Total loudness steady (LRA under 4), -14 LUFS.
- Story: opens with a flat, strange claim; escalates with witnesses, authorities who dismiss it, evidence (camera, note, file); last shot is the biggest and closest, ends dead on a half-second tape glitch.
- Vary within the style: new place, creature, props, one accent colour and chord per story, and slightly the narrator blend (am_michael, am_onyx, am_fenrir, bm_lewis; always deep, always acted). Do not reuse the bus, the driver or the man in the hat.
Keep our own rules above the reference: it says "this is a true story", shows missing children and a clown; we never claim a story is true, never harm children, never copy its characters or plot.
Where the older rules below disagree with this section (scene count, caption placement, pauses, sound), this section wins.

## Picture rules
- 1080x1920, 30 fps, 7-12 scenes of 2.5-5.5 s. Something moves in every shot. Frame 0 already shows the hook image and readable text.
- `horror.py` gives Canvas, rect/vgrad/glow/text, limb/hand/torso people, Rain, Caption, camera, bloom, finish, encode, and Mix for sound. story.py must define `SC` and the same `__main__` block as the first story.
- Captions show the spoken words, timed with them (start = line start in the scene, step = line length / word count). Place on dark, quiet areas, between y=230 and y=1450, clear of faces and hands (YouTube covers the bottom and the right edge).
- Check: text readable over its background, nothing cut at the edges, hands and faces look right at full size, the scare image is creepy and not cartoonish, scenes bright enough for a phone.

## Sound rules
- Voice lines must not overlap; leave 0.4 s or more between scenes' lines. `cut` = the moment everything goes silent, 0.5 s before the end.
- Voice 10-15 dB over the music. Low drones are inaudible on phones: carry the mood with mid-range sounds. Put the biggest hit on the twist.
- Every line must come back right in HEARD (numbers written as digits are fine). Reword a line that does not.

## If something fails
Do not publish a video that failed a check. Fix it; if it cannot be fixed in time, leave that slot empty and tell the owner which one and why. Keep going with the other slot.
