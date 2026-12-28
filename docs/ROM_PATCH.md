# The self-contained ROM patch

One xdelta turns the decrypted Japanese .cci into a .cci with Team Rocket Slime's
RC1 translation and the fix-up's changes inside. No SD files, no patcher, no Luma.

## Why RC1 needed the SD card, and what changed

RC1's `code.ips` adds a loader in the padding after the end of .text (va 0x3EBCC8)
and hooks the game in three places:

| where | what RC1 does | ROM patch (fix-up 16) |
|---|---|---|
| va 0x100000 (entry) | reserves 1 MB RW at 0x0C000000 for the script | same, branch retargeted to the moved loader (0x3EBE88) |
| va 0x105900 | mounts the SD card as `_:` and reads `/fti/rocket_slime_3ds/tables.bin` with FSUSER_OpenFileDirectly (archive 9), no fallback | branch retargeted (0x3EBEBC); reads the game's own RomFS instead (below) |
| va 0x2B0E1C (game's file open) | tries `_:/fti/rocket_slime_3ds/<path>` first, falls back to the RomFS file | removed: the routine is retail again |

The last row changed in fix-up 16. Every file the game needs is in the rebuilt
RomFS, but the hook still looked on the SD card first, about 540 misses before the
title screen. A test build with the hook took 1 minute 50 to start on an original
3DS; with the word at va 0x2B0E20 back to retail `E1A06000` (`mov r6, r0`) it
started fast. In the moved-loader code that word was the branch `EA04EC51`; RC1
itself branches from the word before, 0x2B0E1C.

## Where the loader is now

Since fix-up 15 (never released, so first shipped in 16) the loader is moved from
0x3EBCC8 to 0x3EBE4C..0x3EBFF4, the end of the same page (`tools/loader_move.py`).
The declared .text size ends at 0x3EBCC8, and when
`sd:/luma/titles/000400000005C300/romfs` exists Luma writes 276 to 284 bytes there,
over RC1's loader. The move also leaves the file-open function's `push` in place, so
Luma can still find it, and in the SD update's copy redirects only `rom:` paths.
This has been checked in a CPU simulation; on a console, fix-up 16 starts with an
empty `romfs` folder there.

Loader edits for the ROM (each old word is asserted before patching):

| va | old | new |
|---|---|---|
| 0x3EBEF4 | `mov r3, #9` (SD) | `mov r3, #3` (own RomFS) |
| 0x3EBF08 | `mov r5, #3` (ASCII path) | `mov r5, #2` (binary path) |
| 0x3EBF18 | `mov r5, #0x21` | `mov r5, #0xc` |
| 0x3EBF40 | `mov r2, #0` (read offset) | `ldr r2, =0x4BD10` |
| 0x3EBF50 | `ldr r4, [sp, #0x10]` (GetSize) | `ldr r4, =942610` |
| literal 0x3EBFEC | 0x3EBE4C (path string) | 0x3EBE40 (12 zero bytes) |

The literal pool slots the two `ldr` rows read from are at 0x3EBFF4 (0x4BD10) and
0x3EBFF8 (942610). Outside the move itself, the shipped code differs from retail plus
RC1's `code.ips` with the loader moved in sixteen words: the eight above, the
file-open word, the keyboard word and the six rank-name words below.

One more word, outside the loader, since fix-up 2: the name-entry keyboard's reset
routine calls its set-page function with page 0 (hiragana). The edit makes it page 2,
the ABC tab.

| va | old | new |
|---|---|---|
| 0x3B61E8 | `mov r1, #0` (hiragana) | `mov r1, #2` (ABC) |

Six more words since fix-up 12, for the rank-up message. The game keeps the names it
drops into a line (the `{1F:xA0}` inserts; slot 10 is the rank name) in 32 slots of 17
halfwords, 16 characters and a NUL, so a longer rank name was cut off ("Sun-bright
Princ"). Each slot is now 32 halfwords, 31 characters and a NUL. The table is allocated,
initialised, written and read in four places and all of them use the slot size, so they
change together. The slot count stays 32.

| va | old | new |
|---|---|---|
| 0x100AA0 | alloc size 2+32*0x22 (`0x442`) | 2+32*0x40 (`0x802`) |
| 0x101900 | constructor stride `ip*17` | `ip*32` (`lsl r2, ip, #5`) |
| 0x10190C | constructor cap `mov r4, #16` | `mov r4, #0x1f` (cosmetic) |
| 0x27F5B4 | setter stride `r1*17` | `r1*32` (`lsl r1, r1, #5`) |
| 0x27F5C4 | setter cap `mov r3, #0x11` | `mov r3, #0x20` |
| 0x3BBED0 | getter stride `r1*17` | `r1*32` (`lsl r1, r1, #5`) |

The player card has its own buffer, widened in fix-up 3; this one is the rank-up
notice's. The SD update's `code.ips` carries the same six words, the keyboard word
and the moved loader. It keeps the file-open hook, because its files are on the SD
card.

Archive 3 with a 12-byte zero binary path opens RomFS level 3 raw, the same way
libctru's romfsInit does. 0x4BD10 is where `tables.bin` sits in level 3 of the
rebuilt RomFS; the build script computes it and checks the bytes. Call targets were
confirmed by their IPC headers: 0x2B99C4 sends 0x08030204 (OpenFileDirectly),
0x2E63A4 sends 0x080200C2 (Read), 0x2E64A8 sends 0x08040000 (GetSize).

## The HOME Menu banner and name

The HOME Menu banner is `banner.bnr` in the ExeFS: a CBMD holding one LZ11-compressed
CGFX model and the banner sound. The model's logo is its own 512x128 RGBA4 texture,
and it's the title screen's logo (`Layout/Title_upper.arc`, `timg/title.bclim`,
336x128 RGBA4) placed 88 texels from the left. `tools/home_banner.py` copies RC1's
English `title.bclim` into that texture texel for texel, recompresses the model and
keeps the sound byte-identical, 0x20-aligned. Nothing is resampled because both
textures are RGBA4. The new banner is 125,816 bytes against the retail 125,976, so
it fits the ExeFS as it was.

`icon.icn` (SMDH) gets "Dragon Quest Heroes: Rocket Slime 3" as the short title,
"Dragon Quest Heroes: Rocket Slime 3" / "Pirate & Platywag" as the long title and
"SQUARE ENIX" as publisher, in all 12 language slots. The icon picture and every
other field are unchanged.

Neither file is stored in this repo: both are made at build time from the player's
retail ExeFS and the overlay, and `build_rom.py` checks the inputs are retail and the
outputs match the approved md5s (banner a07c524d..., icon 49bb0286...).

## Building it

The build scripts are `tools/build_rom.py` (with `tools/loader_move.py` and `tools/home_banner.py`) and `tools/make_rom_xdelta.py` (they
need 3dstool, ctrtool, xdelta3 and RC1's `code.ips`, which is inside
`RS3DS-v1.0RC1.zip` on
[Team Rocket Slime's releases page](https://github.com/teamrocketslime/RS3DS-Releases/releases)).
The build uses 3dstool with `--not-encrypt` and `--not-pad`, recompresses the code
with `-z`, zeroes the card
seed at 0x1010, and re-extracts every part to compare it with what went in. The patch is encoded against a copy of the retail
file with its 0x4000 header scrambled (the decryptor writes a random card seed at
0x1010..0x103B, so no two dumps match there), with `-a` and `-A`. Released patches
since fix-up 10 also scramble 0xA00 bytes at 0x4000, 0x200 at 0x4C00 and the icon at
0x224800 (0x36C0 bytes up to fix-up 14, 0x3800 in 16), so that cartridge dumps work; `tools/make_rom_xdelta.py` here does only the
0x4000 header.

## Verified for fix-up 16

- the .cci is 395,366,400 bytes, sha256
  bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7
- its unpacked code has `E1A06000` at 0x2B0E20 and the loader words above; the first
  byte used after the end of .text is at 0x3EBE4C, 388 bytes on
- compared with fix-up 14's build files, 40 game files differ (38 layout archives,
  `tables.bin` and `ShipBattleMessage.bmd`); `tables.bin` is still 942,610 bytes
  (md5 06a189f9d9148cc5765c75468b17d22b)
- patch 5,194,439 B, no local paths inside and no application header; decodes to the
  same .cci from the real dump and from two card-like dumps, and a copy with one real
  game byte changed in the RomFS is refused
- the SD update's `tables.bin` equals the ROM's, and the script passed in a
  simulation of GodMode9
- Azahar: title, name entry, loading a save and Slimenia Harbor, with no `/fti`
  lookups
- a short run on an original 3DS from a CIA of this .cci: starts fast, plays
  normally. An earlier build of 16, with the loader at the same address, started with an
  empty `romfs` folder on the card. The SD update has not been run on a console

## Verified for fix-up 14

- one archive differs from fix-up 13's: `Layout/Customize/Ship_lower.arc`, the ship
  customise screen's layout. Compared with fix-up 13's .cci, the RomFS file list is
  identical (3,820 files) and that archive is the only file that differs; inside it the
  entry table is identical (51 entries, same offsets and sizes) and only the four slot-label
  pictures (`top_body`, `top_bow`, `top_mast`, `top_accessory`, each 8,232 bytes, 95 x 22
  RGBA4) differ, 16,556 bytes in all, with the same picture footers as before
- the script is the same file as fix-up 13's (`tables.bin`, 942,610 bytes, md5
  a34d0e96b4a86b2b5d3832a8eff0037b, equal in both ROMs)
- the ExeFS is identical to fix-up 13's byte for byte (code, banner, icon, logo, exheader
  and plain region), so every code word above is as it was; the NCCH header and its
  card-info copy differ by 31 bytes each, which is the RomFS hash
- the .cci is 395,370,496 bytes
- the four pictures decoded from the built .cci equal the finished redraws pixel for pixel
  (0 of 2,090 differ in each, alpha included); the same decode of fix-up 13's .cci differs
  by 519, 502, 594 and 730 pixels
- patch 5,406,659 B, no local paths inside and no application header; decodes to the same
  .cci (sha256 0bcba4cd443993b71238204142f549c9ee6649aa3799b1a5d08e9a5d6e878dce) from the
  real dump, from two dumps with a different random seed and from two card-like dumps with
  the header, ExeFS header and icon bytes also randomised; a copy with one real game byte
  changed in the RomFS is refused. No freshly decrypted copy was tried as a source
- the SD update carries the changed layout (its `update.bpm` covers the whole game data
  folder, and `Ship_lower.arc` is patched in it); its `code.ips` is byte for byte the one
  fix-up 13 shipped (6,551 bytes), its `tables.bin` equals the ROM's, and the script run
  in a simulation of GodMode9 passed every check
- Azahar: the final ROM boots (title, name entry, opening narration, first two Hooly pages,
  read row for row the same as fix-up 13's); nothing saved, saves unchanged by hash
- not checked: the customise screen was not reached on the emulator, so how the four pictures
  sit in its plates is unseen

## Verified for fix-up 13

- only the script (`tables.bin`) changed: compared with fix-up 12's .cci, the RomFS file
  list is identical (3,820 files) and the one file that differs is `tables.bin`, equal to
  its source file (942,610 bytes, same size as before, md5
  a34d0e96b4a86b2b5d3832a8eff0037b); 120 script entries changed and nothing else in it
- the ExeFS is identical to fix-up 12's byte for byte (code, banner, icon and logo), and
  the exheader and plain region compare equal, so every code word above is as it was; the
  NCCH header and its card-info copy differ by 32 bytes each, which is the RomFS hash
- the .cci is 395,370,496 bytes
- patch 5,407,965 B, no local paths inside and no application header; decodes to the
  same .cci (sha256 4c297c2210ff57189e198b13e6f2a44cc79011685e57eed7fe591621d72363a7)
  from the real dump, from two dumps with a different random seed and from two
  card-like dumps with the header, ExeFS header and icon bytes also randomised; a copy
  with one real game byte changed in the RomFS is refused
- the SD update's `code.ips` is byte for byte the one fix-up 12 shipped (6,551 bytes),
  its other patch file is fix-up 12's, and the `tables.bin` in its zip equals the ROM's
- Azahar: the final ROM boots (title, name entry, opening narration with entry 660's
  third page on two rows); a substitution build showed entries 1346, 3619, 2472 and 3085 with
  their new breaks, no word split, nothing at the edge, no third row.

## Verified for fix-up 12

- three things changed: the script (`tables.bin`), two layout files (`Layout/Shop_lower.arc`
  and `Layout/Customize/Ship_lower.arc`) and six words of code. Compared with fix-up 11's
  .cci, the RomFS file list is identical (3,820 files) and the differing RomFS files are
  those three, each equal to its source file; the two layout files are the same size and
  differ only in six edited letter-spacing floats (five in the shop, one in the customise
  list's parts-name pane)
- the decompressed code differs from fix-up 11's in the six words above and nothing else;
  read back from the built .cci, 0x100AA0 is 0x802, 0x101900 is `lsl r2, ip, #5`,
  0x10190C is `mov r4, #0x1f`, 0x27F5B4 and 0x3BBED0 are `lsl r1, r1, #5` and 0x27F5C4 is
  `mov r3, #0x20`; the recompressed `.code` went from 2,090,524 to 2,090,528 bytes
- the ExeFS banner, icon and logo, the exheader and the plain region are identical to
  fix-up 11's, so the HOME Menu banner and name are unchanged
- the .cci is 395,370,496 bytes
- patch 5,407,997 B, no local paths inside and no application header; decodes to the
  same .cci (sha256 189afd6e502c501f194a5dbdd7ef4856e220088ae9ffbd508184c44971b5f8b9)
  from the real dump, from two dumps with a different random seed and from two
  card-like dumps with the header, ExeFS header and icon bytes also randomised; a copy
  with one real game byte changed in the RomFS is refused
- the SD update's `code.ips` (RC1's code plus the keyboard word and these six) applied to
  the clean code gives the same code as the ROM's, except for the loader words that only
  the ROM build changes (the own-RomFS `tables.bin` loader above)
- Azahar: the final ROM boots (title, name entry, opening). A scratch build with two
  extra test words filling every slot at boot showed two adjacent slots of 30 characters
  each, intact (fix-up 11's code: 15; the constructor loop copies one less than its cap),
  which shows the new 64-byte slot spacing on screen.

## Verified for fix-up 11

- only the script (`tables.bin`) changed: compared with fix-up 10's .cci, the differing
  bytes are `tables.bin`'s data, the RomFS hash tree (levels 1 and 2 and the master
  hash) and the NCCH header with its card-info copy, and nothing else; the RomFS file
  layout is identical, `tables.bin` is the same size and in the same place (0x4BD10)
- the ExeFS is identical to fix-up 10's (same sha256; `code.bin`, banner, icon and
  exheader compare equal), so the loader edits above and the keyboard word are unchanged
- the patched .cci boots in Azahar
- patch 4,561,373 B, no local paths inside and no application header; decodes to the
  same .cci (sha256 1df12ba91fdebc5ebd7b8fb81e6ebbbb6bc702a28902bb874504796fd9e947f2)
  from the real dump, from two dumps with a different random seed and from two
  card-like dumps with the header, ExeFS header and icon bytes also randomised; a copy
  with one real game byte changed is refused

## Verified for fix-up 10 (2026-09-16, patch re-encoded 2026-09-26)

- built from the same overlay as fix-up 9; compared sector by sector with fix-up 9's
  .cci, only the NCCH and ExeFS headers, the card-info copy of the NCCH header and the
  banner and icon bytes differ (code and RomFS identical)
- banner and icon re-extracted from the built .cci match the approved md5s
- installed in Azahar from a CIA of this .cci: the HOME Menu shows the English banner
  and name, and the game starts from the HOME Menu to the English title screen
- the released patch also scrubs the card-info header at 0x4000..0x4A00, the ExeFS
  header and the ExeFS icon before encoding, on top of the 0x4000 header scramble
  above, so it decodes a cartridge dump whose block-0 bytes differ from a console
  install's; the first upload, encoded against the 0x4000 header alone, refused those
  dumps
- patch 4,561,520 B, no local paths inside; decodes to the same .cci
  (sha256 2e39f00d8bc13a098de173f4da553bce8d52ec1d1b34d365fff9f4c4e4be0db4) from the
  real dump, from dumps with a different random seed, and from a card-like dump with
  the header, ExeFS header and icon bytes also randomised

## Verified for fix-up 9 (2026-09-14)

- unpacked code.bin equals the known clean code (md5 ab181c1d...)
- `tables.bin` sits at level-3 offset 0x4BD10, 942,610 bytes, same as in fix-up 1
- patched .cci boots in Azahar with no SD folder and no mods: English title,
  menus, narration and tutorial
- patch 4,460,185 B, no local paths inside; decodes to the same .cci
  (sha256 57dc9c5ba7b6f35ad86b11775259273fcaa3e58cec21c81a9010f4ef7d5a3958) from the
  real dump and from two dumps with a different random seed

Each release is checked the same way. The patch size and result hash for every
release are on its release page.

Players who had RC1 installed should remove `sd:/fti/rocket_slime_3ds/` and
`sd:/luma/titles/000400000005C300/code.ips` (Luma would apply RC1's code patch
again, which brings the SD lookups and the SD script loader back).
