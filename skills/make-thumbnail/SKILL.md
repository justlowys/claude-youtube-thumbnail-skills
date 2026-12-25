---
name: make-thumbnail
description: Make YouTube thumbnails for one video, from the video itself to checked 1280x720 files. Picks a named style from the style menu, writes the words, builds the picture in HTML from real frames, renders it and checks it at feed size. Use for "make a thumbnail", "thumbnail options for this video", "build the thumbnail in the X style", "more thumbnail ideas".
---

# Make a thumbnail

Goal: a thumbnail that gets the click in the feed and tells the truth about the video.
Done means: 3 to 6 different concepts, each rendered at 1280x720, each read at 168 px wide, each set next to 3 rival thumbnails, best first, with the one real problem of each named.

`$KIT` means this plugin's folder: `${CLAUDE_PLUGIN_ROOT}`. On Windows type `python` where this says `python3`. The styles are in `$KIT/styles/STYLES.md`, one folder each with `STYLE.md`, `sample.jpg` and, for most, a working `example.html`.

## Hard rules
- A real person's face never goes into an image generator, not even as a style reference. Their pixels come only from frames of their own video or their own photos, cut out with `$KIT/scripts/cutout.py`. A generator may make backgrounds, rooms, props and textures with no person in them.
- The words name a stake, not the topic. The title carries the topic. The thumbnail adds what the viewer could lose, win or is not being told. The words never repeat the title.
- 2 to 5 words. Numbers as numerals. The words come from what the speaker says in the video, or a claim the owner approved.
- One focal point. If you can not say what the eye lands on first, cut something.
- Every word must read at 168 px wide. If it does not, make it bigger or cut it.
- A round is 3 to 6 different concepts: a different picture idea or main subject. A colour swap or one changed word is not a new concept.

## Step 1. Read the video
Run once: `python3 "$KIT/scripts/kit.py" start "<video or its folder>" "<work folder>"`. It checks the tools, prints the title and transcript files and the style table, and saves `frames.png` (the video, full size frames in `frames/`) and `styles.png` (every style's sample). Look at both pictures. There is no need to read the scripts' code.

Get the title (and title options), the promise, and the transcript of the first 2 minutes at least. No transcript file: ask the user for one. Write down:
1. The concrete things named: objects, places, documents, screens, tools.
2. Every number, with where it comes from.
3. The story moments: the person, the mistake, the result.
4. The method taught: the steps, the parts, the framework.
5. The enemy or the deadline.
6. The speaker's own short lines that could be 2 to 4 words of text.

## Step 2. Pick 3 to 6 picture ideas
Turn the best items from step 1 into one picture each: a hero object or scene only this video has, plus words the speaker said. Then match each idea to the style that shows it best, using the style table step 1 printed. Pick by video type and by the idea:
- A method or framework: Whiteboard Teacher, Icon Row.
- One number or result: Big Number, Proof On Screen, Handheld Sign.
- A before and after or a contrast: Two Sides.
- One striking object: Hero Object.
- A strong opinion: Studio Claim, Giant Word, Editorial Line.
- A guest or a conversation: Face-Off.
Use the names in STYLES.md; the list above is a short guide.

## Step 3. Write a brief per concept, then show the briefs
Fields: Style, Picture (one sentence), Background, Words (exact, with source), Face (which frame, which side, how big), Props, Mood, Why it gets the click. Show the briefs to the user and let them pick, rewrite or say "build all".

## Step 4. Build
Read `STYLE.md` and `example.html` for the styles you picked, all in one command.

1. Copy the style's `example.html` into the work folder as the start. Keep the layout and the method; change the colours and fonts to the brand's own.
2. Person: pick 3 to 5 frames where the face shows the feeling the words need (eyes open, mouth set, no blur). Cut out the best with `python3 "$KIT/scripts/cutout.py" "frame.jpg" "person.png"`.
   No person (the user never shows their face, or there is none in the footage)? The real object or screen from the video takes the person's place and size in the layout. It works with `cutout.py` too.
3. Background and props: real footage, a real screenshot, or a generated plate with no person in it. Dense and real beats a flat backdrop plus a sticker.
4. Put the person in the light of the scene: match the colour, add a soft rim light on the edge that faces the light, add a contact shadow where they touch a surface. Never wash out the face or make the body see-through.
5. Words are live HTML text, so they can change later.
6. Put one comment in each file, for the options page: `<!-- NOTE style | words and where they come from | the one real problem -->`.

## Step 5. Check (use the `check-thumbnail` skill)
Get the rivals once: `python3 "$KIT/scripts/kit.py" rivals "<search words a viewer would type>" "<work folder>"`.
Then render all options together, best first: `python3 "$KIT/scripts/kit.py" check "<work folder>" "<video title>" "a.html" "b.html" "c.html"`. Each option gets `<name>.png`, `<name>-168.png` and `<name>-check.png` (full size, with the feed row at 168 px next to the 3 rivals).

Look at every `-check.png` yourself. Where a detail is in doubt (a cut-out edge, small print), open the full `.png`. Then run the checks in `check-thumbnail`. Fix and re-render. Two rounds at most, then show what you have with its open problem.

## Step 6. Show
One page or folder: every option, best first, full size and 168 px, the style it uses, the words and their source, and the one real problem. The check command writes that page (`index.html`) from the NOTE comments, in the order you list the files: run it once more if the order or a note changes. Uploading and A/B tests are the owner's job. Test at most 3 at a time, with the current thumbnail as the control.
