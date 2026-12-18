---
name: check-thumbnail
description: Check a YouTube thumbnail before anyone sees it - feed-size reading, one focal point, face, words against the title, and a side by side with 3 rival thumbnails. Use for "check this thumbnail", "is this thumbnail good", "score these thumbnails", or after make-thumbnail renders.
---

# Check a thumbnail

Run every check on every option. Write PASS or FAIL with the reason. A thumbnail with a FAIL goes back to build, or is shown with the failure named.

## 1. Feed size
Open the `-168.png` copy (168x94, the size of a thumbnail in the phone feed). Read every word on it.
- FAIL if any word can not be read at that size.
- FAIL if you can not say what it is about in one second.

## 2. One focal point
Name the one thing the eye lands on first. FAIL if there are two things fighting for it.

## 3. Face (when there is one)
- The face is real: from the person's own video or photos. FAIL if a generator made or changed it.
- Eyes open and sharp, the whole head in the frame with a little room above it, the feeling matches the words.
- Nothing covers the eyes or mouth.

## 4. Words
- 2 to 5 words. Numbers as numerals.
- They add a stake to the title; they do not repeat it. Put the title under the thumbnail and read both together.
- Every claim is true and comes from the video or the owner.

## 5. The corner and the edges
- Nothing important in the bottom right corner: YouTube puts the video length there.
- Text at least 40 px from each edge.

## 6. Side by side
Get 3 thumbnails that rank for the same search or sit in the same niche. Put ours next to them at 168 px wide, in a row, with titles under each.
- FAIL if ours looks like theirs (the same colours, the same layout, the same face pose).
- FAIL if ours is the one you would skip.

## 7. Score
Give a fresh reviewer (a new chat or a helper agent that did not build it) only the picture, the title and the 3 rivals. No notes from the builder. Ask for a score from 1 to 10 on: clear in one second, one focal point, face, words, stands out from the rivals. Under 8: fix the 2 things it names, re-render, score once more. Stop after 2 rounds.
