try:
    import posix as _os

    _env = _os.environ
    _IN = (_env.get(b"MAKEFUN_INPUT_DIR") or b"/input").decode()
    _OUT = (_env.get(b"MAKEFUN_OUTPUT_DIR") or b"/output").decode()

    def _read_all(path):
        fd = _os.open(path, 0)
        chunks = []
        while True:
            b = _os.read(fd, 1048576)
            if not b:
                break
            chunks.append(b)
        _os.close(fd)
        return chunks[0] if len(chunks) == 1 else b"".join(chunks)

    def _write_all(path, buf):
        fd = _os.open(path, 577, 420)
        _os.write(fd, buf)
        _os.close(fd)

except ImportError:
    import nt as _os

    _env = _os.environ
    _IN = _env.get("MAKEFUN_INPUT_DIR") or "/input"
    _OUT = _env.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _read_all = lambda p: open(p, "rb").read()
    _write_all = lambda p, b: open(p, "wb").write(b)

_TRANS = b"0" * 46 + b"1" + b"0" * 22 + b"1" + b"0" * 13 + b"1" + b"0" * 172


def solve():
    name = next((n for n in _os.listdir(_IN) if n.endswith(".in")), "")
    if not name:
        return
    data = _read_all(f"{_IN}/{name}")
    if b"\r" in data:
        data = data.replace(b"\r", b"")

    find = data.find
    nl = find(10)
    t = int(data[:nl])
    pos = nl + 1
    out = []
    append = out.append
    to_str = str
    trans = _TRANS

    for _ in range(t):
        nl = find(10, pos)
        sp = find(32, pos, nl)
        r = int(data[pos:sp])
        c = int(data[sp + 1 : nl])
        pos = nl + 1
        w = c + 1
        end = pos + r * w

        s = find(83, pos, end)
        e = find(69, pos, end)
        sr, sc = divmod(s - pos, w)
        er, ec = divmod(e - pos, w)
        if sr == er:
            lo, hi = (s, e) if s < e else (e, s)
            if find(35, lo, hi) == -1:
                append(to_str(hi - lo))
                pos = end
                continue

        md = (sr - er if sr >= er else er - sr) + (sc - ec if sc >= ec else ec - sc)
        if md == 1:
            append("1")
            pos = end
            continue

        f1 = 1 << (end - 1 - s)
        f2 = 1 << (end - 1 - e)
        rem = int(data[pos:end].translate(trans), 2) ^ f1 ^ f2
        pre = (md - 1) >> 1

        for _ in range(pre):
            f1 = ((f1 << 1) | (f1 >> 1) | (f1 << w) | (f1 >> w)) & rem
            if not f1:
                append("-1")
                break
            rem ^= f1
            f2 = ((f2 << 1) | (f2 >> 1) | (f2 << w) | (f2 >> w)) & rem
            if not f2:
                append("-1")
                break
            rem ^= f2
        else:
            steps = pre << 1
            while True:
                nxt = (f1 << 1) | (f1 >> 1) | (f1 << w) | (f1 >> w)
                if nxt & f2:
                    append(to_str(steps + 1))
                    break
                f1 = nxt & rem
                if not f1:
                    append("-1")
                    break
                rem ^= f1

                nxt = (f2 << 1) | (f2 >> 1) | (f2 << w) | (f2 >> w)
                if nxt & f1:
                    append(to_str(steps + 2))
                    break
                f2 = nxt & rem
                if not f2:
                    append("-1")
                    break
                rem ^= f2
                steps += 2

        pos = end

    _write_all(f"{_OUT}/{name[:-3]}.out", ("\n".join(out) + "\n").encode())


solve()
