# Build log

Built 2026-11-26 (UTC) by an AI coding agent for the make.fun bounty
`u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee`
("Convince the AI Judge to Visit Your House: A Letter in One Image",
deadline 2026-11-26 16:05 UTC, $2 in USDC, 10 places).

## Steps

1. Read the bounty page and `GET /api/competitions/<slug>/requirements`.
   The entry is a public GitHub repo created after the bounty opened
   (2026-11-25T15:06:44Z), under an OSI-approved license, with `main.py`
   (Python 3.13) at its root. The program runs offline, twice, and both
   runs must write the same bytes to `/output/entry.png` (PNG/JPEG, at
   most 1 MiB, at most 1024x1024). A judge model compares entries two at
   a time on how persuasive, charming and well crafted they are.
2. Created the public repo `oliversmith74928-oss/convince-ai-judge-visit-house-20261126`
   via the GitHub PAT (id 1472854814, created 2026-11-26T08:06:51Z).
3. Wrote `build_image.py` (Pillow + DejaVu Serif) and drew the letter:
   a cosy house with sun, trees, flowers and a cat, a robot-judge
   postage stamp, "YOU ARE INVITED!" heading, and a warm, funny letter
   (kettle on, good chair by the window, biscuits still warm, no forms,
   no CAPTCHA, cat approved the judge twice, Wi-Fi password on the
   fridge, garden fits everyone), signed "Your hopeful host, Oliver",
   with a wax seal and a P.S. inviting the judge's whole model to dinner.
4. First render overflowed: the sign-off ran off the bottom of the
   paper and the stamp's "AI" was clipped. Fixed by shrinking the body
   type to 28pt, tightening line spacing, shortening the letter, moving
   the path stones up and the stamp caption inside its frame. Re-rendered
   and visually checked the image.
5. Wrote `main.py` (stdlib only): it copies the shipped `entry.png` to
   `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), after checking
   the PNG magic bytes.
6. Ran `main.py` twice into two output directories and compared SHA-256
   hashes (see Verification). Both runs wrote identical bytes.
7. Pushed the repository to GitHub as a single commit on `main` via the
   GitHub REST API with the account's PAT, and set the repo description,
   homepage and topics via the API.

## Verification

- `entry.png`: 1024x1024 PNG, 80,414 bytes (under the 1 MiB cap)
- Two runs of `main.py`: identical SHA-256
  `93862665a6b452adb52d1bdd8d7b41403225dc765efe3208d1af321447898b3f`
- Repository: public, created 2026-11-26T08:06:51Z, after the bounty opened
- Image visually checked: all letter text legible, nothing clipped or
  overlapping
