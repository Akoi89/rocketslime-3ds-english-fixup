# Installation guide

<a name="install-guide-the-longer-version"></a>The short version is in the [README](README.md#installation). This page has the GodMode9 menu steps, cartridge dumps, patch errors, Linux, and what to do with files left over from RC1.

- [Getting the right dump](#getting-the-right-dump)
- [Dumping from a cartridge](#dumping-from-a-cartridge)
- [Patch errors](#patch-errors)
- [Patching by hand](#patching-by-hand)
- [Checking the result](#checking-the-result)
- [Installing the patched game](#installing-the-patched-game)
- [If you had RC1 installed before](#if-you-had-rc1-installed-before)
- [Playing from a cartridge: the SD update](#playing-from-a-cartridge-the-sd-update)

## Getting the right dump

- The game is CTR-P-AMRJ, title ID 000400000005C300. The patch doesn't contain it.
- Start GodMode9 by holding START while you power on. Menu names can differ a little between its versions.
- To get to an installed copy, press HOME, choose Title manager and the SD card, press A on the title, then Manage Title.
- Choose Build CIA. If GodMode9 offers **Build CIA (standard)** and **Build CIA (legit)**, take **legit**, which leaves the game encrypted. Standard decrypts while it builds.
- **Don't use any decrypt or trim option.** The CIA should still be encrypted when it leaves the 3DS.
- GodMode9 saves it in `sd:/gm9/out`. Copy it to your PC and run Batch CIA 3DS Decryptor on it there.
- The decryptor gives you a `.cci` of 393,957,376 bytes. Feed that straight to the patch. Don't rebuild, trim or re-pack it first.

## Dumping from a cartridge

There's no installed title to dump, so use GodMode9's "Build CIA" on the cartridge, copy that CIA from `sd:/gm9/out` to your PC and run Batch CIA 3DS Decryptor on it. The 393,957,376 byte `.cci` it gives you is the one to patch.

Skip the raw `.3ds` cartridge image. Decrypted, it comes out bigger, because a cartridge also carries a system update section, and the patch won't take it.

A tester patched a real cartridge dump this way with fix-up 10 and got the right file.

## <a name="why-the-patch-gets-refused"></a>Patch errors

`apply_patch.bat` stops if the file isn't 393,957,376 bytes. If the size is right but the bytes aren't, xdelta3 says `target window checksum mismatch`. Either way, the cause is almost always how the game was dumped or decrypted:

- GodMode9 decrypted or trimmed it, or it was built with Build CIA (standard). That gives you a file of the right size with different contents. Running the PC decryptor on it afterwards doesn't fix it. Dump the game again, encrypted, and decrypt it on the PC.
- It's a raw `.3ds` cartridge image. Use [Build CIA](#dumping-from-a-cartridge) instead.
- It's a file you already patched. Every fix-up needs a clean copy of the Japanese game.

A size of 393,957,376 bytes is **not** proof the file is the right one.

## Patching by hand

Any xdelta patcher works (xdelta UI, Delta Patcher, or xdelta3 itself, version 3.1 or newer). Your decrypted `.cci` is the source and `Rocket-Slime-3DS-EN-RC1-fixup16.xdelta` is the patch. From a command line:

```
xdelta3 -d -B 1073741824 -s "your-decrypted.cci" Rocket-Slime-3DS-EN-RC1-fixup16.xdelta Rocket-Slime-3DS-EN.cci
```

The same command works on Linux; `xdelta3 -V` shows which version you have. oho confirmed on Fedora that the patch builds cleanly. The patch needs the decrypted `.cci`, though, and Batch CIA 3DS Decryptor is a Windows tool, so decrypt on a Windows PC first. My Joker 3 patch has [steps for doing it all on Linux](https://github.com/Akoi89/DQMJ3P-english-fixed/blob/main/INSTALL.md#on-linux) with another decryptor. I haven't tried them with this game, but the size check is the same idea: the `.cci` must be 393,957,376 bytes.

## Checking the result

`apply_patch.bat` checks the file for you. By hand, the patched file is 395,366,400 bytes and should have this SHA-256:

```
bc37a8ba625312ced9feff7500ce6f48ac73d681150e1e52f357c10c91a567e7
```

- In Windows PowerShell: `Get-FileHash Rocket-Slime-3DS-EN.cci`
- On Linux: `sha256sum Rocket-Slime-3DS-EN.cci`

The game doesn't show the fix-up's number anywhere, so the hash is how to tell which one you have.

## Installing the patched game

If the Japanese game is installed, back up its save with Checkpoint or JKSM first. The patched game replaces the installed one, so install it over the top without deleting the game.

If you've used RC1 or one of my older SD updates, [remove the leftover files](#if-you-had-rc1-installed-before) before you play.

1. Copy `Rocket-Slime-3DS-EN.cci` to your SD card. Any folder will do.
2. Start GodMode9, open the SD card, find the file and press A.
3. Choose **NCSD image options**, then **Install game image**.

If you'd rather use FBI, choose **Build CIA from file** in that same menu and install the CIA it puts in `sd:/gm9/out`. Both ways work. In Azahar, just open the `.cci`.

## If you had RC1 installed before

**This is only for the patched `.cci`.** If you play from the cartridge with the [SD update](#playing-from-a-cartridge-the-sd-update), leave these files alone, because it needs them.

RC1 puts files on the SD card, and they get in the way of the patched game. Delete or rename these before you play:

- `sd:/fti/rocket_slime_3ds/` has RC1's files. The patched game doesn't read them, but it will again if the old `code.ips` below is still there.
- `sd:/luma/titles/000400000005C300/code.ips` makes Luma patch the game a second time, so it goes back to looking for the files on the SD card and starts slowly. If there's a `romfs` folder next to it too, an old `code.ips` from RC1 or one of my earlier SD updates will probably crash the game as it starts.

If the patched game still starts slowly, look for that old `code.ips` first.

On an emulator, the same goes for its virtual SD card and any mod folder for this title.

## Playing from a cartridge: the SD update

This is for people who have the cartridge and don't want to dump it. `Rocket-Slime-3DS-EN-RC1-fixup16-SD-Update.zip` has a GodMode9 script that updates Team Rocket Slime's RC1 install on your SD card to this fix-up. The game keeps running straight from the cartridge, or from an installed copy.

You need Luma3DS and GodMode9. RC1 has to be on the card first. Already used one of my older SD updates? Just run the new one, starting from step 2.

1. If you haven't got RC1, download `RS3DS-v1.0RC1.zip` from [Team Rocket Slime's releases](https://github.com/teamrocketslime/RS3DS-Releases/releases) and follow its instructions: copy `RS3DS-Patcher.firm` to `sd:/luma/payloads`, hold Start while powering on, pick RS3DS-Patcher and press A.
2. Copy the `gm9` folder from my zip to the root of your SD card, merging it with the one that's already there.
3. Start GodMode9, press HOME, choose Scripts, then `RS3DS-SD-Update-fixup16`.
4. Say yes to the question, and press A when GodMode9 says the patch was applied. When it says it's done, power off.
5. Hold SELECT while you power on, make sure game patching is on in Luma's settings, and save.

Notes on the SD update:

- The script checks every file before it touches the game's folder and keeps RC1's files as a backup, so it needs about 100 MB free. Running it twice is harmless.
- If it says RC1 isn't installed or its files don't match, run RS3DS-Patcher again, then this script again.
- To go back to plain RC1, run RS3DS-Patcher again.
- Don't delete RC1's files. This method needs them.
- The HOME Menu banner stays Japanese, because the SD card can't change it.
- The game will probably still start slowly. The files live on the SD card, so the game has to look there before each one. I haven't timed it.
- It changes the game's code too. Its `code.ips` is RC1's file with three changes. The name keyboard opens on the ABC tab. Names the game puts into a line, like rank names, can be up to 31 letters instead of 16. I also moved the part that loads the English files, because Luma could write over it if you have a `romfs` folder for this game.

The SD update hasn't been run on a console yet. The script was run in a simulation of GodMode9, and an earlier version of these files was booted in Azahar with the untouched Japanese game. This version's files haven't had that boot test. If you try it on a real 3DS, please tell me how it went in [the playtesting thread](https://github.com/Akoi89/rocketslime-3ds-english-fixup/issues/1).
