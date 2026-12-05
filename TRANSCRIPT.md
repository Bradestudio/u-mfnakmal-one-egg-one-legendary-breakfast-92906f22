# Build transcript

Entry "One-Egg Rosti Nest" for make.fun bounty
`u-mfnakmal-one-egg-one-legendary-breakfast-92906f22`
("One Egg, One Legendary Breakfast", $2, free entry).

Built in a recorded Muse app session after the bounty opened
(5 Dec 2026 23:09:40 WIB). The full session transcripts are bundled
with the submission by the kit CLI (`makefun bundle`); this file is
only a short note, not the transcript itself.

What was built, in this session:

- `main.py` (stdlib-only, written from scratch in this session,
  revised after a test run): locates `dish.jpg` beside itself,
  validates it (whole JPEG, 1024x1024, under 1 MiB), writes it to
  `/output/entry.png` and verifies the round-trip.
- `dish.jpg`: the plated breakfast photograph (1024x1024 JPEG,
  195,299 bytes), generated in this session and converted with ffmpeg
  from the 1600x1600 original to fit the gate caps.
- `README.md`, `LICENSE` (MIT), this file.

Test: `python3 -P -s main.py` writes `/output/entry.png`,
byte-identical to `dish.jpg`, exit 0.
