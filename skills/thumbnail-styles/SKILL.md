---
name: thumbnail-styles
description: The menu of named YouTube thumbnail styles, each with a sample, what it is for, when to use it and a build recipe. Use for "which thumbnail style", "show me the thumbnail styles", "make it in the X style", "what style fits a podcast / tutorial / case study / list", or when make-thumbnail picks a style.
---

# Thumbnail styles

`$KIT` means this plugin's folder: `${CLAUDE_PLUGIN_ROOT}`.

1. Read `$KIT/styles/STYLES.md`. It lists every style with what it is made for and when to use it.
2. Pick by two things: the video type (talking head, podcast or interview, tutorial, case study or result, list) and the one idea the thumbnail must show (an opinion, a number, a method, a contrast, an object, a guest).
3. Open `$KIT/styles/<id>/STYLE.md` for the full recipe and `sample.jpg` to see it. Show the user the sample before you build.
4. Start the build from `$KIT/styles/<id>/example.html`. Keep the layout and the method. Change colours and fonts to the user's brand. Swap the sample picture for the user's own frames. To render and check it: `python3 "$KIT/scripts/render.py" "thumb.html" "thumb.png"` (`python` on Windows), then the `check-thumbnail` skill.

Each style is a method, not a look. "It's the style, not the colours": two thumbnails in the same style can use different colours, fonts and people.

Every style's proof line counts outliers: videos with 10 times or more the views of their channel's typical video, posted in the 6 months before the kit was made. Treat them as direction, not a promise. The user's own test decides.

If no style fits, say so, and build from the closest one with the change named.
