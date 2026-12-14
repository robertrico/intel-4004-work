"""Convert a GAL22V10 JEDEC (5892 fuses, GAL mode with UES) into ATF22V10C PAL mode (5828 fuses).

ATF22V10C datasheet (Microchip doc0735, Table 10-1, p. 9): one chip, three JEDEC sizes.
PAL mode 5828 fuses (programmer device "ATF22V10C"), GAL mode 5892 with the 64-bit UES
("ATF22V10C(UES)"), power-down mode 5893. galette and galasm write GAL mode. minipro's
"ATF22V10C" entry is 5828 bits, and a 5892-fuse file written to it fails verify at fuse 5830.

Fuses 0-5827 (array, AR, SP, S0/S1) are the same in both modes; the UES sits at 5828-5891.
This keeps 0-5827, drops the UES, and recomputes the fuse checksum (16-bit sum of the fuses
packed 8 per byte, fuse n at bit n % 8) and the transmission checksum (16-bit sum of every
byte from STX through ETX).

    python3 jed_pal.py in.jed out.jed
"""
import re
import sys

STX, ETX = "\x02", "\x03"
PAL = 5828


def parse(text):
    body = text[text.index(STX) + 1:text.index(ETX)] if STX in text else text
    fields = [f.strip() for f in body.split("*")]
    qf = int(next(f[2:] for f in fields if f.startswith("QF")))
    default = next((int(f[1:]) for f in fields if re.fullmatch(r"F[01]", f)), 0)
    fuses = [default] * qf
    for f in fields:
        if f.startswith("L"):
            addr, bits = f[1:].split(None, 1)
            bits = re.sub(r"\s", "", bits)
            for i, b in enumerate(bits):
                fuses[int(addr) + i] = int(b)
    declared = next((int(f[1:], 16) for f in fields if f.startswith("C")), None)
    return fuses, declared


def fuse_checksum(fuses):
    total = 0
    for i in range(0, len(fuses), 8):
        byte = sum(b << k for k, b in enumerate(fuses[i:i + 8]))
        total += byte
    return total & 0xFFFF


def write(fuses, header):
    lines = [STX + header, "*QP24", f"*QF{len(fuses)}", "*F0", "*G0"]
    for a in range(0, len(fuses), 32):
        chunk = fuses[a:a + 32]
        if any(chunk):  # F0 covers the all-zero rows
            lines.append(f"*L{a:05d} " + "".join(map(str, chunk)))
    lines.append(f"*C{fuse_checksum(fuses):04X}")
    lines.append("*" + ETX)
    body = "\r\n".join(lines)
    xsum = sum(body.encode("ascii")) & 0xFFFF
    return body + f"{xsum:04X}\r\n"


def main(src, dst):
    text = open(src, encoding="ascii").read()
    fuses, declared = parse(text)
    got = fuse_checksum(fuses)
    if declared is not None and got != declared:
        sys.exit(f"{src}: fuse checksum mismatch, file says {declared:04X}, computed {got:04X}; not converting")
    print(f"{src}: {len(fuses)} fuses, checksum {got:04X} matches the file")
    if len(fuses) not in (5892, PAL):
        sys.exit(f"{src}: expected 5892 or 5828 fuses, got {len(fuses)}")
    pal = fuses[:PAL]
    header = f"ATF22V10C PAL mode (5828 fuses), converted from {src.split('/')[-1]} by jed_pal.py\r\n"
    open(dst, "w", encoding="ascii", newline="").write(write(pal, header))
    back, decl = parse(open(dst, encoding="ascii").read())
    assert back == pal and decl == fuse_checksum(pal)
    print(f"{dst}: {len(pal)} fuses, checksum {fuse_checksum(pal):04X}, re-read OK")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
