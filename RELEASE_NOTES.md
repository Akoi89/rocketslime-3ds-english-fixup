# Release notes

This is an unofficial fix-up on top of Team Rocket Slime's English RC1 translation of
Slime MoriMori Dragon Quest 3 on 3DS; the translation, the RC1 patch and the choices
in it are Team Rocket Slime's own work. This project only fixes things that were
broken in that release, applied as a single xdelta patch to your own decrypted
Japanese game file.

## What this build fixes

- **Slow start.** The game looked on the SD card for a replacement before every file
  it opened. On a real original 3DS a test build that did this took 1 minute 50 to
  start. The patched `.cci` no longer does it. The cartridge / SD update still has to,
  so it's probably still slow.
- **A crash with a `romfs` folder.** Another mod's `romfs` folder for this game could
  make Luma write over part of the patch and probably stop it starting (seen only in a
  simulation). The patch's code has moved out of the way.
- **Text that ran outside its box.** Dialogue, notices, shop lists, reward and pop-up
  messages, map name tags, goal lines and rank names used to split in the middle of a
  word or push words out of sight. They're measured to fit now, long names included, though
  I haven't seen every one on screen.
- **Wrong or missing facts.** The script was read against the Japanese again: reversed
  instructions, wrong places, dropped pages and facts, lines cleared before you could
  read them, prize messages that didn't name
  the prize, and requests for several things that had no plural.
- **Naval-battle shouts and character voices.** Checked line by line against the
  Japanese, restoring lines that had been softened, reversed, or made to sound like a
  different character. Twelve recruitable monsters also carry their battle verbal tic
  into ordinary dialogue.
- **Names that didn't match.** Place signs and area title cards now use the same names
  as the text, and Dr. Cid is Ducktor Cid everywhere.
- **The keyboard and menus.** Name entry opens on the English letters with its missing
  Z key back, leftover Japanese punctuation is gone, and clipped words like "Stor" on
  the trade screen and short speed words are written out.
- **Pictures with text in them.** The HOME Menu banner and software name are in
  English, the ship customise screen's Hull, Bow, Mast and Decor labels are redrawn in
  the game's own blocky lettering.

## Version history

- **Fix-up 16:** faster start on a real 3DS, another full pass over the script and the
  battle shouts, map tags, pop-ups, goal lines and plurals fixed, and place signs
  matched to the text. It includes everything in fix-up 15, which was never released:
  the `romfs` folder crash fix and the treasure password prize names. The game's code
  changed. To use it, patch a clean copy of the game again.
- **Fix-up 14:** the ship customise screen's Hull, Bow, Mast and Decor labels redrawn by hand
  in the game's own blocky lettering.
- **Fix-up 13:** lines, notices and reward messages that could split a word when a long name
  fills in now break between words.
- **Fix-up 12:** five problems rjl77 found on a 3DS: split words in the naval tutorial, reward
  messages, long names in the shop and customise lists, and long rank names cut off in the
  rank-up message. The game's code changed.
- **Fix-up 11:** lines with your name in them break right after the name, typos and grammar
  slips are fixed, and crude wording is toned down.
- **Fix-up 10** (2026-09-16, patch re-uploaded 2026-09-26): HOME Menu banner and
  software name now read in English; the game itself is unchanged from fix-up 9. The
  re-uploaded patch also accepts cartridge dumps; to patch a cartridge dump with a copy
  downloaded before 27 September 2026, download it again.
- **Fix-up 9:** long item and monster names no longer run past their text box, and
  item, place and character names are capitalised to match the game's own spelling.
- **Fix-up 8:** twelve of the recruitable monsters gained their own speech quirk in
  ordinary dialogue, matching the one they already had in naval-battle shouts.
- **Fix-up 7:** the main cast's lines were checked against the Japanese to restore
  their established voice where it had slipped.
- **Fix-up 6:** naval-battle shouts checked against the Japanese, speaker names made
  consistent, and lines that fill in a reward or item name adjusted so a long name
  always starts its own line.
- **Fix-up 5:** every line read against the Japanese script found inside the game,
  for facts and for message formatting and page breaks.
- **Fix-up 4:** restored a naval warning line that an earlier fix-up had accidentally
  cut short, and corrected misspelled words across the dialogue, menus and shouts.
- **Fix-up 3:** centred area names in their plate on the map screen, and fixed rank
  names on the player card that were being cut off.
- **Fix-up 2:** the name keyboard opens on the English letter page, three lines that
  paused mid-sentence now pause at the end of a sentence instead, and the two
  game-over hints were retranslated from the Japanese.
- **Fix-up 1:** the first release, Team Rocket Slime's English RC1 translation with a
  set of fixes layered on top: dialogue that ran wider than its text box, lines
  cleared from the screen before they could be read, the missing keyboard letter and
  leftover Japanese punctuation, a clipped speaker name, and a few other small text
  issues.

## Known problems

- The title screen still says v1.0 RC1. This is a fix-up layered on Team Rocket
  Slime's release, not a new version of it, so their version number stays.
- Nobody fluent in Japanese has checked the fix-up's rewordings by hand. They were
  compared with the Japanese script using AI tools, so if a line reads wrong, tell me.
- Most of the game hasn't been checked on screen. A player on Reddit finished it on a
  real console with an earlier version and saw two issues, but I don't have the details.
  Nobody has reported a full run on fix-up 16 yet. The most detailed report is rjl77's,
  into the second island and part of a naval battle with fix-up 10. Many menus, the customise screen,
  the player card, the maps and a naval battle have since been opened on an emulator
  with a test-only patch. [TESTING.md](TESTING.md) is the full account of what has and
  hasn't been checked.
- If you play from a cartridge using the SD update method instead of patching a
  `.cci`, the HOME Menu banner stays Japanese, since the banner lives in a part of the
  game the SD card can't change. It will probably also start slowly (not measured), and
  it hasn't been run on a console.

## Files

- `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta`: the patch on its own.
- `Rocket-Slime-3DS-EN-RC1-fixup16-RHDN.zip`: the same patch plus xdelta3.exe, a
  drag-and-drop `apply_patch.bat` and a plain-text readme.
- `Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip`: for playing from a cartridge, or an
  existing RC1 install, without dumping and patching a `.cci`; needs RC1's own patcher
  run first.
- The patch is built against a decrypted Japanese `.cci` (CTR-P-AMRJ), 393,957,376
  bytes.
- The patched result is 395,366,400 bytes and should have SHA-256 hash
  `bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7`.

## Credits

Translation and the RC1 patch: Team Rocket Slime. Fix-up: Akoi89. Thanks to oho for
the first report from real hardware, and for confirming the patch builds cleanly on
Fedora. Thanks to rjl77 for sticking with the cartridge route through four rounds of
checks until it worked, for the first cartridge dump played on a console, and for the
five text problems on a 3DS that fix-up 12 fixes.
