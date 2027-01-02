# Rocket Slime 3DS - Updated English Patch

Team Rocket Slime translated *Slime MoriMori Dragon Quest 3*, the Japan-only third Rocket Slime game, into English and released it as [v1.0 RC1](https://github.com/teamrocketslime/RS3DS-Releases). This is an unofficial update to that translation. It corrects mistranslated naval battle orders, story dialogue and item descriptions, fixes text that overflowed or was cut off, and, in the full patch, removes the SD card check RC1 makes before every file the game opens ([details](#performance)).

The full translation is included in one patch for your own copy of the Japanese game.

<a name="slime-morimori-dragon-quest-3-rocket-slime-3ds-fixed-english-build"></a><a name="-download-fix-up-16"></a>[Download](https://github.com/Akoi89/rocketslime-3ds-english-fixup/releases/latest) | [Installation](#installation) | [Changelog](RELEASE_NOTES.md) | [Report a bug](https://github.com/Akoi89/rocketslime-3ds-english-fixup/issues/1)

The current version is fix-up 16. Most people need the file ending in `-RHDN.zip`, which is the full patch with a Windows patcher. You don't need RC1 for it.

<p>
<img src="images/title.png" width="400" alt="The English title screen: Dragon Quest Heroes Rocket Slime 3, Pirate and Platywag, over a slime ship at sea">
<img src="images/dialogue.png" width="400" alt="Hooly explaining the Elasto Blast to the hero on the deck of a ship, in English">
<img src="images/battle.png" width="400" alt="A naval battle: two slime ships at sea, one of them hit by a cannonball">
<img src="images/manor.png" width="400" alt="The Funadel Manor name card, in English, shown on entering the area">
</p>

## <a name="what-the-fix-up-changes"></a><a name="whats-fixed"></a>Changes from RC1

### Translation corrections

I compared the script with the Japanese text in the game, with [LLM help](#how-it-works). 1041 of the 4064 script strings and 145 of the 918 naval battle shouts are now worded differently from RC1. Here are three examples from naval battles:

| | Japanese | RC1 | This patch |
|---|---|---|---|
| Crew order | タマを　けりかえせ！ | Kick back invaders! | Kick the ammo back! |
| Crew order | ひを　けしてまわれ！ | Stop incoming fire! | Put out the fires! |
| Crew shout, when the ship is boarded | テキが　はいってきたから　まもるマミ！ | Nobody will disturb us now! | Boarders! Defend the ship! |

- Corrected reversed instructions, wrong locations and missing information in dialogue, requests and item descriptions.
- Revised main cast dialogue and battle shouts that sounded out of character.
- Gave twelve recruitable monsters the same speech quirks in conversation that they have in battle.
- Matched place signs and area title cards to the names used in the dialogue, and changed Dr. Cid to Ducktor Cid throughout.
- Translated the HOME Menu banner and software name, and replaced leftover Japanese punctuation.

### Bug fixes

- Fixed dialogue, map labels, pop-ups and objective text that overflowed their boxes or split in the middle of a word.
- Fixed cut-off battle shouts, rank names, menu text and a speaker name. One shout ended at "I'll freeze their cannonfi".
- Fixed lines that were cleared from the screen before they could be read.
- Restored the missing Z key on the name entry keyboard, which now opens on the English letters.
- Moved patch code that Luma could overwrite if the SD card had a `romfs` folder for this game (`sd:/luma/titles/000400000005C300/romfs`). That would probably crash the game at startup, though I've only seen it in a simulation.

### Performance

- Removed the SD card check RC1 makes before every file the game opens. On my original 3DS, an unreleased build of fix-up 16 that still had it took 1 minute 50 seconds to start. The finished patch starts quickly, but I haven't timed it or RC1.

The [release notes](RELEASE_NOTES.md) list the changes in each version.

## <a name="what-you-need"></a>Requirements

- A 3DS with custom firmware (Luma3DS) and GodMode9, or the Azahar emulator to play on a PC. The full patch needs a dump made on a 3DS, even if you play in Azahar.
- The Japanese game (CTR-P-AMRJ), dumped as an **encrypted** CIA from an installed copy or a [cartridge](INSTALL.md#dumping-from-a-cartridge).
- A Windows PC for the decryptor. Once you have the decrypted file, you can also apply the patch on Linux. See [Patching by hand](INSTALL.md#patching-by-hand).
- [Batch CIA 3DS Decryptor](https://gbatemp.net/download/batch-cia-3ds-decryptor.35098/download?version=35152) from GBAtemp.

You don't need RC1's patcher, RC1's files on the SD card or Luma's game patching. Everything is inside the patched game. To play from a cartridge without dumping it, see [Other installation methods](#other-installation-methods).

> [!IMPORTANT]
> **Dump the game as an encrypted CIA and decrypt it on the PC, not in GodMode9.** GodMode9's own decrypt option produces a file of the right size but with different contents, and the patch will refuse it.

## <a name="how-to-apply"></a><a name="install"></a>Installation

If you already have RC1, an older SD update or an older fix-up, read [Updating](#updating) before you start.

1. In GodMode9, build a CIA of the game. If it offers Build CIA (legit) and Build CIA (standard), pick **legit**. **Don't decrypt or trim it in GodMode9.** Copy the encrypted CIA to your PC. The menu steps are in the installation guide, for an [installed game](INSTALL.md#getting-the-right-dump) or a [cartridge](INSTALL.md#dumping-from-a-cartridge).
2. Extract Batch CIA 3DS Decryptor to a new folder, put the CIA in it and run `Batch CIA 3DS Decryptor.bat`. It makes a file ending in `-decrypted.cci`.
3. Right-click the `-decrypted.cci` file, choose Properties and check Size, not Size on disk. It must be 393,957,376 bytes. If it isn't, stop and see [Patch errors](INSTALL.md#patch-errors).
4. Download `Rocket-Slime-3DS-EN-RC1-fixup16-RHDN.zip`, listed under Assets on the [latest release](https://github.com/Akoi89/rocketslime-3ds-english-fixup/releases/latest), and extract it to another new folder.
5. Drag the decrypted `.cci` onto `apply_patch.bat`. It makes `Rocket-Slime-3DS-EN.cci` in the same folder as `apply_patch.bat` and checks it. Only continue if it says "Done, and the hash matches". If it doesn't, see [Patch errors](INSTALL.md#patch-errors).
6. If the Japanese game is installed on your 3DS, back up its save with Checkpoint or JKSM. The patched game replaces the installed one, so install it over the top without deleting the game first.
7. On a 3DS, copy `Rocket-Slime-3DS-EN.cci` to your SD card and install it with GodMode9. FBI can't install a `.cci`. The menu steps are under [Installing the patched game](INSTALL.md#installing-the-patched-game). In Azahar, just open `Rocket-Slime-3DS-EN.cci`.
8. Start the game. The title screen and the HOME Menu banner should be in English. The title screen still says v1.0 RC1, which is expected.

## <a name="updating-from-an-older-version"></a><a name="if-you-had-rc1-installed-before"></a>Updating

**From an older fix-up**

Back up your save with Checkpoint or JKSM. Apply the new patch to your clean decrypted Japanese `.cci`, not to an English `.cci` you made earlier. Install the result over the old version without deleting the game first.

**From RC1, or one of my older SD updates, to the patched game**

Back up your save with Checkpoint or JKSM. RC1 and the older SD updates leave files on your SD card that interfere with the patched game, so delete or rename these if they're there:

- the folder `sd:/fti/rocket_slime_3ds/`
- the file `sd:/luma/titles/000400000005C300/code.ips`

Then follow the installation steps above. The [installation guide](INSTALL.md#if-you-had-rc1-installed-before) explains what the files do, and covers emulators.

**If you want to keep playing from the cartridge with RC1's files on the SD card**

This also applies to an installed copy of the unpatched Japanese game. Don't delete RC1's files. Run the new [SD update](INSTALL.md#playing-from-a-cartridge-the-sd-update), which needs them.

## <a name="other-ways-to-install-and-play"></a>Other installation methods

- <a name="playing-from-a-cartridge-cartridge--sd-update-requires-rc1"></a>`Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip` updates an RC1 install on your SD card to fix-up 16, so you can play from the cartridge without dumping it. The HOME Menu banner stays Japanese, and the game will probably still start slowly because this method keeps the SD card checks. The SD update hasn't been run on a console. [SD update steps](INSTALL.md#playing-from-a-cartridge-the-sd-update)
- `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta` is the same patch without the Windows patcher, for use with your own xdelta program. [Patching by hand](INSTALL.md#patching-by-hand) has the command.

## <a name="if-something-goes-wrong"></a>Troubleshooting

- The patch is refused, or xdelta reports "target window checksum mismatch": this is almost always caused by how the game was dumped or decrypted. Check your steps against [Patch errors](INSTALL.md#patch-errors).
- The full patch still takes a minute or two to start: look for an old `code.ips` from RC1 or one of my older SD updates, and [delete or rename it](INSTALL.md#if-you-had-rc1-installed-before). If you use the SD update, keep that file. The SD update needs it and will probably start slowly anyway.
- The full patch crashes at startup: check for the same old `code.ips`, especially if there's a `romfs` folder next to it.

## <a name="known-problems"></a>Known issues

- The title screen still shows v1.0 RC1. I left Team Rocket Slime's version number in place because this is an update to their release.
- The game froze once for a tester who pressed HOME from the pause menu on fix-up 10. It hasn't been reproduced or linked to the patch. If it happens to you, tell me which menu you were on.
- Nobody fluent in Japanese has checked the revised wording, so some lines may still be wrong.

## <a name="tested-on"></a><a name="if-something-looks-wrong"></a><a name="testing-and-reports"></a>Testing

Fix-up 16 started quickly and ran without problems in a short session on my original 3DS. In Azahar it boots, accepts a name, loads a save and reaches Slimenia Harbor. On earlier builds of it, I used a test-only patch to check the maps, a naval battle and many of the menus. Every changed line was measured against its text box.

A player on Reddit finished the game on a console with an earlier version and mentioned two issues, but I don't have the details. rjl77 played into the second island with fix-up 10. Nobody has reported a full playthrough of fix-up 16, and I haven't seen most of the game on screen. [TESTING.md](TESTING.md) has the full record.

Report bugs in [the playtesting thread](https://github.com/Akoi89/rocketslime-3ds-english-fixup/issues/1), with the screen or area where you saw the problem.

## File sizes and hashes

Your decrypted Japanese `.cci` must be 393,957,376 bytes. Its SHA-256 differs from one dump to the next, so there is no reference hash for it. A matching size alone doesn't prove the file is right.

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Rocket-Slime-3DS-EN.cci` (the patched game) | 395,366,400 | bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7 |
| `Rocket-Slime-3DS-EN-RC1-fixup16-RHDN.zip` | 5,341,828 | 3bb5dfe6ad658473fa4f2712fedfb6b401c9773237c7cf846f234d05086d98fe |
| `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta` | 5,194,439 | adb6b240f3232837eacc4deaddba573e94d4379ef7af0a6f958f5180d4559acd |
| `Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip` | 203,079 | f575c856950f1272008f0d333d7364746ec97255d95ea15c001da5515a00d6fc |

## <a name="all-the-documents"></a>Documentation

- [INSTALL.md](INSTALL.md): detailed installation guide, with the GodMode9 steps, cartridges, Linux and leftover RC1 files
- [RELEASE_NOTES.md](RELEASE_NOTES.md): changes in each version
- [TESTING.md](TESTING.md): what has been tested, and where
- [docs/ROM_PATCH.md](docs/ROM_PATCH.md): how the patch works. The build scripts are in [tools/](tools/).

## Credits

- [Team Rocket Slime](https://github.com/teamrocketslime/RS3DS-Releases): the English translation and the RC1 patch.
- Akoi89: this update, provided as is.
- oho: the first report from real hardware, and confirmation that the patch builds cleanly on Fedora.
- rjl77: four rounds of checks that got cartridge dumps working, the first cartridge dump played on a console, and reporting the five text problems fixed in fix-up 12.

The build scripts in `tools/` and the docs are under the [MIT license](LICENSE). That covers my own work only, not Team Rocket Slime's translation or the game's content.

### <a name="how-it-works"></a><a name="how-the-fixes-were-made"></a>AI assistance

The tooling was written with LLM assistance (Claude, through Claude Code). I directed the work and decided which changes to include. The first 60 or so rewordings, in fix-up 1, came from Gemini's suggestions. The later ones were drafted by Claude and mostly reviewed by another model. The last ninety or so, mostly added plurals, had no second review.
