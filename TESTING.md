# Testing

What has and hasn't been checked for fix-up 16. The translation is Team Rocket
Slime's own work; this project only patches things that were broken in it.

## On a real 3DS

I ran the final fix-up 16 CIA on my own original 3DS on 2026-12-27. It starts fast and
plays fine. It was a short run, not a playthrough. An earlier build of fix-up 16 also
started with an empty `romfs` folder for this game on the card.

The slow start was found the same way. An earlier fix-up 16 test build that still
looked on the SD card before each file took 1 minute 50 to start. The same build
without that started fast (I didn't time it). RC1 and the older fix-ups do the same
lookup, but I didn't time those.

The `romfs` folder crash in fix-up 14 and earlier has only been seen in a simulation.

The SD update zip has not been run on a console.

Earlier console reports, all on fix-up 10:

- I booted and played it on my 3DS, not far. The HOME Menu showed the English banner and
  name.
- oho installed the patched `.cci` straight from GodMode9 and said the first few areas
  looked fine.
- rjl77 patched a cartridge dump, ran it as a CIA on a New 3DS XL, played through the
  first island into the second and part of a naval battle, and saw nothing off in the
  text, menus or maps (issue #1). The game froze once when they pressed HOME from the
  pause menu. It hasn't been reproduced or tied to the patch; on the emulator the HOME
  button misbehaves the same way on the unpatched game.

rjl77 later reported five text problems from fix-up 10 (two naval tutorial lines, two
reward messages, long names in the shop and customise lists, and a cut rank name). All
five were fixed in fix-up 12.

## On the Azahar emulator

The final `.cci` boots, takes a name, loads a save and reaches Slimenia Harbor, with
no SD lookups for the patch's files.

On fix-up 16 builds leading up to it, a test-only code patch (never in the release)
was used to open screens directly. That covered the maps, the world map, a naval
battle, the customise screen, the player card and rank list, treasure and results,
present ribbon, deck, crew, shipyard, ship upgrade, parts shop, trade, goal page, item
info, request details, wireless, StreetPass, Internet, load file and name entry.
Several were fixed because of what showed there. Some screens were opened with empty
lists, so long names weren't seen in them, and a few late fixes were only measured.

Many of the changed dialogue lines were also shown in the game's dialogue box the same
way. Item descriptions and network messages were seen in that box, not their own
windows.

## Checked by measurement

Every changed line was measured against the box it appears in, with the longest names
the game can put in it. The rank-up message and several of the goal lines haven't been
seen on screen.

## What is unknown

A player on Reddit finished the game on a real console with an earlier version and saw
two issues. I don't know which version it was or what the issues were. Nobody has
reported a full run on fix-up 16, and I haven't seen most of the game in normal play. No fluent Japanese reader has gone back over
the rewordings by hand. If you get further than what's above, a report in the issues
tab is the only way this list gets shorter.
