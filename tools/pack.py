#!/usr/bin/env python3
"""Lua kaynagini executor'da calisacak sekilde paketler (XOR + sayisal tablo)."""
import sys

KEY = 90

def pack(src: str) -> str:
    data = src.encode("utf-8")
    nums = ",".join(str(b ^ KEY) for b in data)
    return (
        "local d={%s}\n"
        "local t={}\n"
        "for i=1,#d do t[i]=string.char(bit32.bxor(d[i],%d)) end\n"
        "loadstring(table.concat(t))()\n"
    ) % (nums, KEY)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("kullanim: pack.py <kaynak.lua> <cikti.lua>")
        sys.exit(1)
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        src = f.read()
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(pack(src))
    print("paketlendi:", sys.argv[2])
