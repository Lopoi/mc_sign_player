# Minecraft Sign Video Player

This code will generate a data pack to play (black and white) videos, [like this](https://www.youtube.com/watch?v=b3auCrksujM), using the new (as of snapshot 25w32a) text objects on minecraft signs.

You have to place the signs on the area you want, and dye them white

## Variables

- `video_path`: Path to the video file
- `sign_amount`: The amount of signs used on the square grid
- `output_fps`: FPS of the video
- `start_y`: Y coordinate of the Top left corner sign
- `start_x`: X coordinate of the Top left corner sign
- `fixed_z`: Z coordinate of the Top left corner sign (this code keeps Z fixed, but should be a quick change if you want in other direction)

## Why did you do this?

This code is adapted from the [shelf one](https://www.youtube.com/watch?v=mlofSEBn4AE) so I just wanted to see how hard would be to adapt and learn a bit of the new feature.

## What can be upgraded?

This is more of a list of things I can imagine can be done to make this "more usefull/generic"

- [ ] Add color to it. Should be doable, just gotta predifine some colors and not use just 0/1
- [ ] Generate a command to create the signs where you want and color them white
- [x] Eat some cake