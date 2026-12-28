# Rocket Slime 3DS: English RC1 with the unofficial fix-up

This is [Team Rocket Slime's English translation](https://github.com/teamrocketslime/RS3DS-Releases)
of Slime MoriMori Dragon Quest 3 (version 1.0 RC1) with an unofficial set of fixes
on top, as a single xdelta patch for the Japanese game file. It isn't from Team
Rocket Slime, and the translation is theirs. The title screen still says v1.0 RC1,
that's expected.

With the main patch, everything is inside the patched game file. You don't need RC1's
patcher, files on the SD card, or Luma game patching.

Download it from the [Releases](../../releases) page. There are three files:

- `-RHDN.zip` is the easiest one on Windows. It has the patch, xdelta3.exe, a
  drag-and-drop `apply_patch.bat` and a plain-text readme.
- The bare `.xdelta` is the same patch on its own.
- `-SD-Update.zip` is for [playing from a cartridge](#playing-from-a-cartridge-cartridge--sd-update-requires-rc1),
  and it does need RC1.

## What the fix-up changes

- **Slow start.** RC1, and every fix-up up to 14, looks for a replacement on the SD
  card before each file the game opens, about 540 failed lookups before the title screen. On
  my original 3DS a test build that still did that took 1 minute 50 to start, and the
  same build without it started fast (I didn't time it). I didn't time the older
  releases. Fix-up 16's patched `.cci` no longer does it.
- **The `romfs` folder crash.** Up to fix-up 14, a `romfs` folder for this game under
  `sd:/luma/titles` could make Luma write over part of the patch's code and probably
  crash the start. I've only seen that in a simulation. The code has moved, and fix-up
  16 starts on my 3DS with an empty `romfs` folder there.
- Dialogue and menus corrected against the Japanese script, including
  mistranslations, dropped facts, missing control codes and page breaks,
  clipped or inconsistent character names, and lines that ran wider than
  their text box and got split mid-word.
- Character voices and the naval-battle shouts checked line by line against
  the Japanese, and twelve of the recruitable monsters given their own speech quirk
  in ordinary dialogue to match the one they already had in battle.
- Map name tags, pop-up messages and goal lines that broke in the wrong place now
  fit, requests for more than one thing have plurals, and place signs and title
  cards use the same names as the text.
- Smaller fixes throughout: the name keyboard, the two game-over hints, rank names,
  the treasure password prize messages, the customise screen's slot labels, and a
  number of misspellings.
- The HOME Menu banner and the software's name now show in English instead
  of Japanese.

## If something looks wrong

Tell me. [The playtesting thread](../../issues/1) is the place, and the screen it happened on
is enough to go on. Don't check first to see whether I already know about it. A
duplicate costs me nothing, and something you talked yourself out of reporting costs
me a bug.

Two things are already known, so they're not a surprise:

- **The title screen still says v1.0 RC1.** This is a fix-up layered on Team Rocket
  Slime's release, not a new version of it, so their version number stays.
- **Most of the game hasn't been checked on screen.** A player on Reddit finished it on
  a real console with an earlier version and saw two issues, but I don't have the
  details. Nobody has reported a full run on fix-up 16 yet. The most detailed report is
  rjl77's, into the second island and part of a naval battle with fix-up 10. Many menus, the customise screen,
  the player card, the maps and a naval battle have since been opened on an emulator
  with a test-only patch, which isn't the same as playing to them. If you get further,
  I'd like to hear how it went either way. [TESTING.md](TESTING.md) is the full
  account of what has and hasn't been checked.

[RELEASE_NOTES.md](RELEASE_NOTES.md) has the full list of fixes and a short entry for every fix-up, newest first.

## What you need

A decrypted `.cci` of the Japanese game (CTR-P-AMRJ), the kind Batch CIA 3DS
Decryptor makes. It should be 393,957,376 bytes. The patch doesn't contain the game.

> **Dump the title as an encrypted CIA and decrypt it on the PC.** In GodMode9, dump
> the title to CIA with no decrypt and no trim option, copy that to your computer, and
> run Batch CIA 3DS Decryptor on it there. GodMode9's own decrypt hands you a file of
> the **right size** that isn't the same bytes, and the patch will refuse it. That has
> caught a few people on my other patches, so a size of 393,957,376 matching is not
> proof your file is the right one.

**Dumping from a cartridge?** There's no installed title to dump, so use GodMode9's
"Build CIA" on the cartridge, copy that CIA to your PC and run Batch CIA 3DS
Decryptor on it. The 393,957,376 byte `.cci` it gives you is the one to patch. Skip
the raw `.3ds` cartridge image: decrypted, it comes out bigger, because a cartridge
also carries a system update section, and the patch won't take it. A tester patched
a real cartridge dump this way with fix-up 10 and got the right file.

## How to apply

On Windows, unpack the `-RHDN.zip` and drag your decrypted `.cci` onto
`apply_patch.bat`.

Updating from an earlier fix-up? Patch a clean decrypted copy of the Japanese game
again, not the file you patched last time.

Or use any xdelta patcher (xdelta UI, Delta Patcher, or xdelta3 itself) with your
decrypted `.cci` as the source and `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta` as the
patch. With xdelta3 from a command line:

    xdelta3 -d -B 1073741824 -s "your-decrypted.cci" Rocket-Slime-3DS-EN-RC1-fixup16.xdelta Rocket-Slime-3DS-EN.cci

If the patcher says the source doesn't match, your file isn't the decrypted
Japanese game, or it was made a different way. The exact wording you'll see from
xdelta3 is `target window checksum mismatch`, and it almost always means the dump,
not the patch. Read the box above about GodMode9's own decrypt before anything else.

The patched file is 395,366,400 bytes and should have this SHA-256:

    bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7

In Windows PowerShell: `Get-FileHash Rocket-Slime-3DS-EN.cci`

On a console you have a choice: install the `.cci` directly with GodMode9, or
convert it to a CIA and install that.

## Playing from a cartridge: Cartridge / SD Update (Requires RC1)

If you own the cartridge and don't want to dump it, use the third download:
`Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip`. It's a GodMode9 script that updates
Team Rocket Slime's RC1 install on your SD card to this fix-up, the same files RC1
uses, so the game keeps running straight from the cartridge (or an installed copy).

You need Luma3DS and GodMode9, and RC1's own patcher has to have been run first
(`RS3DS-v1.0RC1.zip` from [their releases](https://github.com/teamrocketslime/RS3DS-Releases/releases)).
Then copy the zip's `gm9` folder to your SD card and run the script from GodMode9's
HOME menu under Scripts. It checks every file before it touches the game's folder,
keeps RC1's files as a backup (about 100 MB), and running it again is harmless. Keep Luma's game patching turned on. Full steps are in the zip's
README.txt.

This one needs the SD files, so skip the "If you had RC1 installed before" section
below: that's only for the patched `.cci`.

This route still looks on the SD card before each file, because its files live there,
so it will probably still start slowly. I haven't timed it.

This update changes the game's code as well as the script. Its `code.ips` is RC1's
with three changes: the name keyboard opens on the ABC tab, names the game drops into
a line (like rank names) can be up to 31 letters instead of 16, and the part that
loads the English files has moved, because Luma could write over it if you had a
`romfs` folder for this game. The HOME Menu banner stays Japanese
this way, because the SD card can't change it.

It's been checked here, not on a console: the script was run in a simulation of
GodMode9. An earlier version of these files was booted in Azahar with the untouched
Japanese game, but this version's files haven't had that boot test. If you try it on
a real 3DS, please tell me how it went in the [issues](../../issues) tab.

## If you had RC1 installed before

RC1 puts files on the SD card, and they get in the way of this version. Delete or
rename these before playing:

- `sd:/fti/rocket_slime_3ds/` (RC1's files. The patched game doesn't read them any more,
  but it will again if the old `code.ips` below is still there)
- `sd:/luma/titles/000400000005C300/code.ips` (Luma would patch the game a second
  time and it would go back to looking for the SD files. If there's a `romfs` folder
  next to it too, an old `code.ips` from RC1 or one of my earlier SD updates will
  probably crash the game as it starts)

If the patched game still starts slowly, look for that old `code.ips` first.

On an emulator, the same goes for its virtual SD card and any mod folder for this
title.

## Tested on

I ran the final fix-up 16, installed as a CIA, on my own original 3DS on 2026-12-27.
It starts fast and plays fine. That was a short run, not a playthrough. An earlier
build of fix-up 16 also started with an empty `romfs` folder for this game on the card. The SD update zip hasn't been
run on a console.

In the Azahar emulator, fix-up 16's `.cci` booted, took a name, loaded a save and
reached Slimenia Harbor. Other screens were opened on earlier fix-up 16 builds with a
test-only patch; [TESTING.md](TESTING.md) says which.

The game froze once for rjl77, on fix-up 10, when they pressed HOME from the pause
menu. I haven't been able to tie that to the patch, so if it happens to you, please
tell me which menu you were on.

## How it works

RC1 loads its script from the SD card at boot. This patch builds the script and
RC1's files into the game itself, changes where RC1's loader reads from, moves that
loader, and stops the game checking the SD card before each file. The
details are in [docs/ROM_PATCH.md](docs/ROM_PATCH.md). The English HOME Menu banner is
made the same way, from your own game file: the build takes the Japanese banner and puts
RC1's English title-screen logo into it.

The tools were written with LLM assistance (Claude, through Claude Code). The
translation itself is Team Rocket Slime's. Most of the width fixes are line breaks
placed by a script that measures each line against the game's own font.

Compared with RC1, 1041 script strings and 145 naval-battle shouts are now worded
differently. Fix-up 1's rewordings, about 60, came from Gemini's suggestions. The
later ones (the game-over hints, the misspellings, the reads against the Japanese
script, the character voice lines, the long-name rewordings) were drafted by Claude
and mostly reviewed by another model before they went in; the last ninety or so,
mostly added plurals, had no second review. Every changed line was measured against its box.
Nobody fluent in Japanese has checked them by hand, so if something reads wrong to
you, please open an [issue](../../issues).

## Credits

Translation and the RC1 patch:
[Team Rocket Slime](https://github.com/teamrocketslime/RS3DS-Releases).
Fix-up: Akoi89. The patch is provided as is.

Thanks to oho for the first report from real hardware, and for confirming the patch
builds cleanly on Fedora. Thanks to rjl77 for sticking with the cartridge route
through four rounds of checks until it worked, for the first cartridge dump
played on a console, and for the five text problems on a 3DS that fix-up 12 fixes.

The build scripts in `tools/` and the docs are under the MIT license
([LICENSE](LICENSE)). That covers my own work only. Team Rocket Slime's translation
and the game's content aren't mine to license, and the license doesn't cover them.
