"""Move RC1's loader out of the place where Luma3DS writes its LayeredFS payload (fix-up 15).

Three problems, all only when luma/titles/000400000005C300/romfs exists and game patching is on:

1. The declared .text size ends at 0x3EBCC8. Luma writes 276..284 bytes there AFTER code.ips or the
   game's own code is loaded. RC1 put its loader (423 bytes) at exactly that address, and the game's first
   instruction branches into it. The loader now sits at the end of the same page (0x3EBE4C..0x3EBFF4),
   with the ROM build's own data around it (ROM_PATH before, ROM_OFF and ROM_SIZE after).
2. Luma looks for the game's TryOpenFile by searching back from a code pattern to the nearest
   `push` (0xE92Dxxxx). RC1's hook replaced that push (0x2B0E1C), so Luma found the function before it
   (0x2B0D60, whose second argument is a small number, not a path). The hook now replaces the second
   instruction (0x2B0E20, mov r6,r0) and the push stays.
3. The hook sent every path except "_:" to the SD overlay through a 126-character stack buffer. With
   LayeredFS live it also gets "lf:/luma/titles/000400000005C300/romfs/...", which needs up to 134.
   It now redirects paths starting with "r" only. "rom:" is the game's only such prefix (at most 99
   characters once redirected), and the only one the overlay has files for.

Old and new must also survive being mixed: a leftover RC1 or fix-up 14 code.ips on the SD card is applied
on top of the fix-up 15 ROM, and the fix-up 15 SD update on top of a fix-up 14 ROM (in a CPU
simulation both crashed at startup with the block at 0x3EBE40). That is why:
- the address is 0x3EBE4C and no other: RC1's record covers 0x3EBCC8..0x3EBE6E and needs a zero byte at
  0x3EBE6F, and the "_:/fti..." string of the moved block must start after that. At 0x3EBE4C the byte at
  0x3EBE6F is the zero that ends the string before it, and the "_:" string starts at 0x3EBE70;
- the SD record at 0x2B0E1C writes both words, the push as well as the branch, so it repairs an older
  ROM's hook.
mixes() checks both points on the bytes.

Since fix-up 16 the ROM build also puts the file-open routine back as retail after this (build_rom.py);
the SD update keeps the hook. Fix-up 15 was never released, so "fix-up 15" above means this move.

relocate(code) takes code with RC1's code.ips applied and nothing else changed in the block.
"""
import struct

BASE = 0x100000
OLD, LEN = 0x3EBCC8, 0x1A8      # RC1 record is 0x1A7 bytes, plus the zero its last literal needs
NEW = 0x3EBE4C
D = NEW - OLD
PAGE_END = 0x3EC000
ROM_PATH, ROM_OFF, ROM_SIZE = 0x3EBE40, 0x3EBFF4, 0x3EBFF8   # ROM build: 12 zero bytes, two literals
LUMA_MAX = 0x11C + 0x20          # largest known payload is 0x11C bytes; keep 32 more clear
TRYOPEN = 0x2B0E1C               # push {r4-r7,lr}; mov r6,r0; ...
PUSH, MOV_R6_R0 = 0xE92D40F0, 0xE1A06000
CMP_R3_UNDERSCORE, CMP_R3_R, BNE = 0xE353005F, 0xE3530072, 0x1A000000
E_ENTRY, E_CMP, E_BEQ, E_TAIL = 0x3EBDE8, 0x3EBDF0, 0x3EBDF4, 0x3EBE5C   # file-open part of the block (old addresses)
POINTERS = {0x3EBE60: 0x3EBCE9, 0x3EBE68: 0x3EBCC8, 0x3EBE6C: 0x3EBCEC}
OUT_BRANCHES = {                 # every branch from the block to the game: site -> (word, target)
    0x3EBD28: (0xEBFB598C, 0x2C2360), 0x3EBD34: (0xEAF450BA, 0x100024),
    0x3EBD44: (0xEBFBE878, 0x2E5F2C), 0x3EBD5C: (0xEBFB3675, 0x2B9738),
    0x3EBDA4: (0xEBFB3706, 0x2B99C4), 0x3EBDB0: (0xEBFBE9BC, 0x2E64A8),
    0x3EBDD4: (0xEBFBE972, 0x2E63A4), 0x3EBDDC: (0xEBFBE987, 0x2E6400),
    0x3EBDF4: (0x0AFB1409, 0x2B0E20), 0x3EBE44: (0xEBFB13F4, 0x2B0E1C),
    0x3EBE5C: (0xEAFB13EF, 0x2B0E20)}
HOOKS = {0x100000: (0xEB0BAF3F, 0x3EBD04), 0x105900: (0xEB0B990C, 0x3EBD38)}

assert NEW + LEN == ROM_OFF and ROM_PATH + 12 == NEW and ROM_PATH >= OLD + LUMA_MAX


def new(va):
    """New address of something that was at `va` inside the old block."""
    assert OLD <= va < OLD + LEN
    return va + D


def branch(word, at, to):
    off = (to - at - 8) >> 2
    assert (to - at) % 4 == 0 and -(1 << 23) <= off < (1 << 23)
    return (word & 0xFF000000) | (off & 0xFFFFFF)


def relocate(code):
    c = bytearray(code)
    rd = lambda va: struct.unpack_from("<I", c, va - BASE)[0]
    wr = lambda va, w: struct.pack_into("<I", c, va - BASE, w)

    # everything is as expected
    assert not any(c[OLD + LEN - BASE:PAGE_END - BASE]), "padding after the block is not empty"
    for table in (OUT_BRANCHES, HOOKS):
        for at, (w, to) in table.items():
            assert rd(at) == w == branch(w, at, to), hex(at)
    for at, w in POINTERS.items():
        assert rd(at) == w, hex(at)
    assert rd(E_ENTRY) == PUSH and rd(E_CMP) == CMP_R3_UNDERSCORE
    assert rd(TRYOPEN) == branch(0xEA000000, TRYOPEN, E_ENTRY) and rd(TRYOPEN + 4) == MOV_R6_R0

    block = bytes(c[OLD - BASE:OLD + LEN - BASE])
    c[OLD - BASE:PAGE_END - BASE] = bytes(PAGE_END - OLD)
    c[NEW - BASE:NEW + LEN - BASE] = block
    for at, (w, to) in OUT_BRANCHES.items():
        wr(new(at), branch(w, new(at), to))
    for at, w in POINTERS.items():
        wr(new(at), new(w))
    for at, (w, to) in HOOKS.items():
        wr(at, branch(w, at, new(to)))

    # hook TryOpenFile on its second instruction: the block's first instruction was the displaced
    # push, now it is the displaced mov, and both ways back go to the third instruction
    wr(TRYOPEN, PUSH)
    wr(TRYOPEN + 4, branch(0xEA000000, TRYOPEN + 4, new(E_ENTRY)))
    wr(new(E_ENTRY), MOV_R6_R0)
    wr(new(E_TAIL), branch(OUT_BRANCHES[E_TAIL][0], new(E_TAIL), TRYOPEN + 8))
    # "not '_' -> redirect" becomes "'r' (rom:) -> redirect"
    wr(new(E_CMP), CMP_R3_R)
    wr(new(E_BEQ), branch(BNE, new(E_BEQ), TRYOPEN + 8))
    return bytes(c)


def records(patch):
    """[(offset, data, raw record bytes)]; raw keeps the run-length records as they are."""
    assert patch[:5] == b"PATCH" and patch[-3:] == b"EOF"
    p, out = 5, []
    while patch[p:p + 3] != b"EOF":
        off = int.from_bytes(patch[p:p + 3], "big")
        size = int.from_bytes(patch[p + 3:p + 5], "big")
        start = p
        p += 5
        if size == 0:
            data = patch[p + 2:p + 3] * int.from_bytes(patch[p:p + 2], "big")
            p += 3
        else:
            data = patch[p:p + size]
            p += size
        out.append((off, data, patch[start:p]))
    assert p == len(patch) - 3
    return out


def rec(off, data):
    assert off != 0x454F46 and 0 < len(data) < 0x10000
    return off, data, off.to_bytes(3, "big") + len(data).to_bytes(2, "big") + data


def ips(recs):
    return b"PATCH" + b"".join(raw for _, _, raw in recs) + b"EOF"


def apply(recs, clean):
    c = bytearray(clean)
    for off, data, _ in recs:
        assert off + len(data) <= len(c)
        c[off:off + len(data)] = data
    return bytes(c)


def relocated_records(rc1_ips, clean):
    """RC1's records with the loader moved. Applied to clean code they give relocate(RC1 code)."""
    old = records(rc1_ips)
    want = relocate(apply(old, clean))
    out, seen = [], []
    for off, data, raw in old:
        va = off + BASE
        if va == OLD:
            seen.append(va)
            end = NEW + len(data)
            while end < PAGE_END and any(want[end - BASE:PAGE_END - BASE]):
                end += 1
            out.append(rec(NEW - BASE, want[NEW - BASE:end - BASE]))
            assert end <= NEW + LEN
        elif va == TRYOPEN:
            seen.append(va)
            out.append(rec(off, want[off:off + 8]))      # the push too, for a ROM that has the old hook
        elif va in HOOKS:
            seen.append(va)
            out.append(rec(off, want[off:off + len(data)]))
        else:
            out.append((off, data, raw))
    assert sorted(seen) == sorted([OLD, TRYOPEN, *HOOKS])
    assert apply(out, clean) == want, "moved IPS does not give the moved code"
    assert records(ips(out)) == out
    return out


def mixes(rc1_ips, clean):
    """A leftover RC1 code.ips over moved code: the bytes both loaders still need are right."""
    old = records(rc1_ips)
    moved = relocate(apply(old, clean))
    mix = apply(old, moved)
    rc1 = apply(old, clean)
    o = lambda va: va - BASE
    assert mix[o(OLD):o(OLD + LEN)] == rc1[o(OLD):o(OLD + LEN)], "old loader is not whole"
    # what the hook at 0x2B0E20 still uses: the file-open part and its string
    s = new(POINTERS[0x3EBE6C])
    assert s >= OLD + LEN and mix[o(s):o(s) + 4] == b"_:/f"
    assert mix[o(s):o(NEW + LEN)] == moved[o(s):o(NEW + LEN)], "new loader is not whole"
    assert mix[o(TRYOPEN) + 4:o(TRYOPEN) + 8] == moved[o(TRYOPEN) + 4:o(TRYOPEN) + 8]
