# The Last Drop

A 12-second Blender animation about a robot that uses its remaining charge to water a seedling.

![Frame 154 — Watering the seedling](shot154.png)
![Frame 275 — The flower opens](shot275.png)

## Playback

Open [LastDrop.blend](LastDrop.blend) in Blender. The file opens on frame 154. Move the pointer over the timeline, press Shift + Left Arrow to return to frame 1, then Space to play. No script execution is needed.

The animation runs at 24 fps for 288 frames. The original scene has no soundtrack. The two PNG previews were rendered at half resolution.

## Timeline

| Frame | Action |
| --- | --- |
| 1 | The robot wakes up |
| 88 | It stops near the seedling |
| 150 | Watering begins |
| 205 | The robot starts shutting down |
| 265 | The flower finishes opening |

## How it works

The scene uses parented objects and keyframes for the robot, falling drops and flower growth. A single camera follows the action. [LastDrop.py](LastDrop.py) is the original AI-assisted Blender Python script. Running it in background mode writes the blend file and both previews next to the script. Use a separate copy when experimenting to preserve your edits.
