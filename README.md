# Slime MoriMori Dragon Quest 3 (Rocket Slime 3DS), fixed English build

Team Rocket Slime's English fan translation of the third Rocket Slime game (3DS, Japan only), with an unofficial set of fixes on top. You get one patch for your own copy of the Japanese game. The translation is [Team Rocket Slime's v1.0 RC1](https://github.com/teamrocketslime/RS3DS-Releases); this build isn't from them and only fixes what was broken in it.

### [⬇ Download fix-up 16](https://github.com/Akoi89/rocketslime-3ds-english-fixup/releases/latest)

Take the file ending in `-RHDN.zip`. The [steps](#how-to-apply) are below.

<p>
<img src="images/title.png" width="400" alt="The English title screen: Dragon Quest Heroes Rocket Slime 3, Pirate and Platywag, over a slime ship at sea">
<img src="images/dialogue.png" width="400" alt="Hooly explaining the Elasto Blast to the hero on the deck of a ship, in English">
<img src="images/battle.png" width="400" alt="A naval battle: two slime ships at sea, one of them hit by a cannonball">
<img src="images/manor.png" width="400" alt="The Funadel Manor name card, in English, shown on entering the area">
</p>

## <a name="what-the-fix-up-changes"></a>What's fixed

- **The slow start.** RC1 and the older fix-ups look on the SD card before every file the game opens. On my original 3DS, a test build that still did that took 1 minute 50 to start. The patched game no longer does it, and starts fast.
- **A crash with a `romfs` folder.** If another mod had left a `romfs` folder for this game on the SD card (`sd:/luma/titles/000400000005C300/romfs`), older versions would probably crash as they started. I've only seen that in a simulation, but I moved the code it affected.
- **Text that said the wrong thing.** I compared the script with the Japanese, with [LLM help](#how-it-works), and fixed wrong instructions, wrong places and missing facts.
- **Text that didn't fit its box.** Dialogue, map tags, pop-ups and goal lines are measured to fit now, so they shouldn't split in the middle of a word any more.
- **Characters who didn't sound like themselves.** The main cast's lines and the naval battle shouts were checked against the Japanese one by one, and twelve of the monsters you can recruit now talk the same way in conversation as they do in battle.
- **Names that didn't match.** Place signs and title cards use the same names as the text.
- **Japanese that was left over,** including the HOME Menu banner and the software's name.
- **The name keyboard and menus.** The keyboard opens on the English letters and has its missing Z back, and clipped menu words are written out.

The [release notes](RELEASE_NOTES.md) have the full list and what each fix-up changed.

## What you need

- A modded 3DS with GodMode9. You have it if you followed the usual modding guide. You can play the result on the 3DS or in the Azahar emulator.
- The Japanese game (CTR-P-AMRJ), dumped from your 3DS as an **encrypted** CIA. A [cartridge](INSTALL.md#dumping-from-a-cartridge) works too.
- A Windows PC, because the decryptor is a Windows tool. The patch itself also works on Linux once you have the decrypted file, see [Patching by hand](INSTALL.md#patching-by-hand).
- [Batch CIA 3DS Decryptor](https://gbatemp.net/download/batch-cia-3ds-decryptor.35098/download?version=35152) (download it from GBAtemp).

Everything is inside the patched game file. You don't need RC1's own patcher, any files on the SD card, or Luma's game patching.

> [!IMPORTANT]
> **Dump the game as an encrypted CIA and decrypt it on the PC, not in GodMode9.** GodMode9's own decrypt gives you a file of the right size with different bytes in it, and the patch will refuse it.

## <a name="how-to-apply"></a>Install

Already have an older fix-up or RC1? Read [Updating](#updating-from-an-older-version) first.

1. In GodMode9, build a CIA of the game and copy it to your PC. **Don't decrypt or trim it there.** Which buttons to press: [installed game](INSTALL.md#getting-the-right-dump) or [cartridge](INSTALL.md#dumping-from-a-cartridge).
2. Extract Batch CIA 3DS Decryptor to a new folder, put the CIA in it and run `Batch CIA 3DS Decryptor.bat`. It makes a file ending in `-decrypted.cci`.
3. Check its size (right click, Properties, the Size line). It must be 393,957,376 bytes. If it isn't, stop and see [Why the patch gets refused](INSTALL.md#why-the-patch-gets-refused).
4. Download `Rocket-Slime-3DS-EN-RC1-fixup16-RHDN.zip`, listed under Assets on the [latest release](https://github.com/Akoi89/rocketslime-3ds-english-fixup/releases/latest), and extract it to another new folder.
5. Drag the decrypted `.cci` onto `apply_patch.bat`. It makes `Rocket-Slime-3DS-EN.cci`, checks it, and says "Done, and the hash matches" when it worked.
6. If the Japanese game is installed on your 3DS, back up your save with Checkpoint or JKSM, because the patched game replaces it.
7. Copy `Rocket-Slime-3DS-EN.cci` to your SD card and install it with GodMode9. FBI can't install a `.cci`. [Which buttons to press](INSTALL.md#installing-the-patched-game). In Azahar, just open the `.cci`.
8. Start the game. The title screen should be in English, and so should the banner on the HOME Menu. The title screen still says v1.0 RC1, and that's expected.

## <a name="if-you-had-rc1-installed-before"></a>Updating from an older version

- **From an older fix-up:** back up your save with Checkpoint or JKSM, patch a clean decrypted copy of the Japanese game again (not the file you patched last time), and install the new one over the old one. Don't delete the game first, since that can take your save with it.
- **From RC1, or one of my older SD updates, to the patched game:** back up your save and follow the Install steps above. RC1 also left files on your SD card that get in the way, so delete or rename the folder `sd:/fti/rocket_slime_3ds/` and the file `sd:/luma/titles/000400000005C300/code.ips` before you play. [Why, and what about emulators](INSTALL.md#if-you-had-rc1-installed-before)
- **Keeping the SD card files instead?** If you play the untouched Japanese game, from the cartridge or installed, with RC1's files on the SD card, don't delete them. Run the new [SD update](INSTALL.md#playing-from-a-cartridge-the-sd-update), which needs them.

## Other ways to install and play

- <a name="playing-from-a-cartridge-cartridge--sd-update-requires-rc1"></a>**The SD update, for playing from the cartridge without dumping it:** `Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip` updates an RC1 install on your SD card to this fix-up. It needs RC1 first, the banner stays Japanese, and it will probably still start slowly. Nobody has tried it on a console yet. [Steps are here](INSTALL.md#playing-from-a-cartridge-the-sd-update).
- **With your own patcher:** the bare `.xdelta` is the same patch. [Patching by hand](INSTALL.md#patching-by-hand) has the command.

## If something goes wrong

- **"target window checksum mismatch", or the patch is refused:** it's almost always the dump, not the patch. Go back to how you dumped, then see [Why the patch gets refused](INSTALL.md#why-the-patch-gets-refused).
- **It still takes a minute or two to start:** look for an old `code.ips` from RC1 or one of my older SD updates. [Which files to delete](INSTALL.md#if-you-had-rc1-installed-before). If you use the SD update, it will probably start slowly anyway.
- **It crashes as it starts:** the same old `code.ips` is the first thing to check, above all if there's a `romfs` folder next to it.

## Known problems

- **The title screen still says v1.0 RC1.** This is a set of fixes on Team Rocket Slime's release, so their version number stays.
- **One freeze on the HOME button.** The game froze once for a tester who pressed HOME from the pause menu, on fix-up 10. I haven't been able to tie it to the patch. If it happens to you, tell me which menu you were on.
- **Some lines may still read wrong.** Nobody fluent in Japanese has checked the fix-up's rewordings by hand.

## <a name="tested-on"></a><a name="if-something-looks-wrong"></a>Testing and reports

- **On my original 3DS:** the final fix-up 16 starts fast and plays fine. That was a short run, not a playthrough.
- **On the Azahar emulator:** it boots, takes a name, loads a save and reaches Slimenia Harbor. On slightly earlier builds I used a test-only patch to jump straight to many of the menus, the maps and a naval battle. I didn't reach them by playing normally, and most of the game hasn't been checked on screen.
- **From players:** someone on Reddit finished the game on a real console with an earlier version and saw two issues, but I don't know what they were. rjl77 played into the second island with fix-up 10. Nobody has reported a full run on fix-up 16 yet.

[TESTING.md](TESTING.md) has the details, and what nobody has seen yet.

Found something? Post it in [the playtesting thread](https://github.com/Akoi89/rocketslime-3ds-english-fixup/issues/1). The screen it happened on is enough to go on. Don't worry about whether I already know, I'd much rather read the same report twice than miss one.

## File sizes and hashes

Your decrypted Japanese `.cci` must be 393,957,376 bytes. The SHA-256 is a file's fingerprint. Yours for that `.cci` differs from one dump to the next, and a matching size alone doesn't prove the file is right.

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `Rocket-Slime-3DS-EN.cci` (what the patch makes) | 395,366,400 | bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7 |
| `Rocket-Slime-3DS-EN-RC1-fixup16-RHDN.zip` | 5,341,828 | 3bb5dfe6ad658473fa4f2712fedfb6b401c9773237c7cf846f234d05086d98fe |
| `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta` | 5,194,439 | adb6b240f3232837eacc4deaddba573e94d4379ef7af0a6f958f5180d4559acd |
| `Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip` | 203,079 | f575c856950f1272008f0d333d7364746ec97255d95ea15c001da5515a00d6fc |

## All the documents

- [INSTALL.md](INSTALL.md): the longer install guide, with the GodMode9 steps, cartridges, Linux and leftover RC1 files
- [RELEASE_NOTES.md](RELEASE_NOTES.md): what each fix-up changed
- [TESTING.md](TESTING.md): what has been checked, where, and what hasn't
- [docs/ROM_PATCH.md](docs/ROM_PATCH.md): how the patch works. The build scripts are in [tools/](tools/).

## Credits

- The translation and the RC1 patch are [Team Rocket Slime](https://github.com/teamrocketslime/RS3DS-Releases)'s work. The fix-up is by Akoi89 and is provided as is.
- oho sent the first report from real hardware and confirmed the patch builds cleanly on Fedora.
- rjl77 stuck with patching a cartridge dump through four rounds of checks until it worked, played the first cartridge dump on a console, and found the five text problems that fix-up 12 fixes.
- The build scripts in `tools/` and the docs are under the [MIT license](LICENSE). That covers my own work only, not Team Rocket Slime's translation or the game's content.

## <a name="how-it-works"></a>How the fixes were made

The tooling was written with LLM assistance (Claude, through Claude Code). Compared with RC1, 1041 script strings and 145 naval battle shouts are now worded differently. The first 60 or so rewordings, in fix-up 1, came from Gemini's suggestions. The later ones were drafted by Claude and mostly reviewed by another model before they went in; the last ninety or so, mostly added plurals, had no second review. Every changed line was measured against its box.
