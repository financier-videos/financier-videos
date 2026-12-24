# Code-made 3D history Shorts: method (24 Dec 2026)
When: a 30-45 s vertical history Short with strong first second. Cost: zero credits. Tools: Blender as a Python module (`pip install bpy`), Kokoro voice, OpenCV. About 14 s per frame at 648x1152 on 4 cores.
1. **Facts first.** Two good sources per surprising line; a separate checker reads the script. Loose numbers get "about" or are dropped.
2. **Script.** 95-130 words. First sentence 8-15 words with the act; joke every 10-15 s; end on irony. No question at the end.
3. **Voice.** `engine/history/vo.py DIR 1.14`, gives vo.wav and words.json. Add silence before the big reveal by cutting the wav and shifting words.
4. **Timeline.** `tl.json`: one row per shot (start, end, optional time map). Cut on the word that names the thing, 0.05-0.1 s early.
5. **Shots.** Each shot is a pair of functions b_NAME (build) and f_NAME(t) (state at local time t). Kit: `b3d/kit.py` (person, face, pose, boats, rigs, trees, fog), `b3d/lake.py` (water with whirlpool, forest, salt cavern, lights). One idea per shot, one main character near the lower third, camera always moving slowly.
6. **Look at stills before rendering**: `ep.py SHOT still 0.5,2 OUT 0.4`. Check: face readable, story event visible at once, no black frame, no floating object, captions area free (68-73% height).
7. **Lessons.** Warm key light plus cool fill, light colours near white (deep orange lamps turn everything brown). Fog 0.006-0.008 or the picture goes milky. Water drops radius under 0.1. From a high camera tilt heads back (neck x = -0.45), or hats cover the eyes and faces look angry. Subsurface off, 2 bounces, 10 samples plus denoiser. Colour contrast is added after rendering (`grade` in render.py).
8. **Render every second frame** (`q.sh`, STEP=2, two queues at once); render.py fills the missing ones by optical flow. It is resumable: finished frames are skipped.
9. **Put together**: `render.py spec3d.json out.mp4` adds captions, labels, sound, music, grade, 1080x1920 24 fps, -14 LUFS.
10. **Review** by someone who sees only the video; fix; then ask for the yes to publish.
11. **From the first review.** Show the claim of the first sentence within 3 s (dry lake on "disappeared"). Fast camera moves need every frame rendered (STEP=1), flow in-betweens ghost there. Captions max 745 px wide, never over faces. Text labels help shots that don't read alone ("SALT MINE"). Punch-in crops (`zoom` in spec) break long calm shots. No more than 2 light flashes a second.
