---
name: check-thumbnail
description: Check a YouTube thumbnail before anyone sees it - feed-size reading, one focal point, face, words against the title, and a side by side with 3 rival thumbnails. Use for "check this thumbnail", "is this thumbnail good", "score these thumbnails", or after make-thumbnail renders.
---

# Check a thumbnail

Run every check on every option. Write PASS or FAIL with the reason. A thumbnail with a FAIL goes back to build, or is shown with the failure named.

Make the pictures first, if they are not made yet. `$KIT` is `${CLAUDE_PLUGIN_ROOT}`; on Windows type `python` for `python3`.
- Rivals: `python3 "$KIT/scripts/kit.py" rivals "<search words>" "<work folder>"`
- From HTML: `python3 "$KIT/scripts/kit.py" check "<work folder>" "<title>" "a.html" "b.html"` writes `<name>-check.png` for each: full size, with the feed row at 168 px next to the rivals.
- Only a picture, no HTML: shrink it to 168x94 with Pillow and put it in a row with the rivals.

## 1. Feed size
Open the `-168.png` copy (168x94, the size of a thumbnail in the phone feed). Read every word on it.
- FAIL if any word can not be read at that size.
- FAIL if you can not say what it is about in one second.

## 2. One focal point
Name the one thing the eye lands on first. FAIL if there are two things fighting for it.

## 3. Face (when there is one)
- The face is real: from the person's own video or photos. FAIL if a generator made or changed it.
- Eyes open and sharp, the feeling matches the words.
- The whole head stays in the frame: the top of the hair is fully inside, with a little room above it. FAIL if the frame edge cuts the hair or the top of the head, on any style.
- No words over or behind the head.
- Nothing covers the eyes or mouth.

## 4. Words
- 2 to 5 words. Numbers as numerals.
- They add a stake to the title; they do not repeat it. Put the title under the thumbnail and read both together.
- Every claim is true and comes from the video or the owner.

## 5. The corner and the edges
- Nothing important in the bottom right corner: YouTube puts the video length there.
- Text at least 40 px from each edge.

## 6. Side by side
Get 3 thumbnails that rank for the same search or sit in the same niche (the `rivals` command above). Put ours next to them at 168 px wide, in a row, with titles under each (the bottom row of `-check.png`).
- FAIL if ours looks like theirs (the same colours, the same layout, the same face pose).
- FAIL if ours is the one you would skip.

## 7. Score
Give a fresh reviewer (a new chat or a helper agent that did not build it) only the picture, the title and the 3 rivals: the `-check.png` files hold all three, so hand it those and nothing else. No notes from the builder. Ask for a score from 1 to 10 on: clear in one second, one focal point, face, words, stands out from the rivals. Under 8: fix the 2 things it names, re-render, score once more. Stop after 2 rounds.

## 8. Measured rules from the blind test (18 Dec 2026)
From a blind test: 69 samples, 23 styles, judged blind against real outliers rated 7+/10 for craft.
- Hair: run the pixel check (`kit.py check` runs it on a Mac; by hand: `swift "$KIT/scripts/headtop.swift" "img.png"`, Mac only, elsewhere look at full size). The top of the person mask must sit at 2% of the height or more below the top edge. A Gemini look is not enough: it passed 2 heads that touched the edge.
- Photo plates: ask for a raw real-shoot look (real room, imperfect light, pores, stray hairs, sensor noise, no gloss, no airbrushing). On spotted face samples the judge's picks fell from 16 of 18 to 11 of 18. The strict rate rose from 20% to 30% when this was applied to all spotted faces.
- Do not run an AI "finishing pass" over the whole composite. It gave no gain (0 of 6) and it risks changing the words.
- Styles with no face (split before/after, arrow on an object, product shot, diagram, cinematic still) fool the judge more than face-led styles. Glossy 3D cartoon and painterly collage were spotted almost every time ("AI smoothing"), so do not offer them without a real-photo version.
- The judge flags type as "programmatic" when it is one font with a plain stroke. Pair a heavy condensed face with an extruded hard shadow, and keep the biggest line inside the style's measured size at 168 px.
- Type that reads designed, not code-set (round 3, 18 Dec): gradient fill from the colour to a darker shade, a stroke of 9 px or more, and the second line in an italic heavy face (Montserrat 900 italic) under a condensed first line. On the 39 samples still spotted after round 2, the overall strict rate rose from 31.9% to 36.2%.
