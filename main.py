try:
    import posix as _os

    _env = _os.environ
    _IN_DIR = (_env.get(b"MAKEFUN_INPUT_DIR") or b"/input").decode()
    _OUT_DIR = (_env.get(b"MAKEFUN_OUTPUT_DIR") or b"/output").decode()

    def _read_all(path: str) -> bytes:
        fd = _os.open(path, 0)
        chunks = []
        while True:
            b = _os.read(fd, 1048576)
            if not b:
                break
            chunks.append(b)
        _os.close(fd)
        return chunks[0] if len(chunks) == 1 else b"".join(chunks)

    def _write_all(path: str, buf: bytes) -> None:
        fd = _os.open(path, 577, 420)  # O_WRONLY | O_CREAT | O_TRUNC, 0644
        _os.write(fd, buf)
        _os.close(fd)

except ImportError:
    import nt as _os

    _env = _os.environ
    _IN_DIR = _env.get("MAKEFUN_INPUT_DIR") or "/input"
    _OUT_DIR = _env.get("MAKEFUN_OUTPUT_DIR") or "/output"

    def _read_all(path: str) -> bytes:
        with open(path, "rb") as f:
            return f.read()

    def _write_all(path: str, buf: bytes) -> None:
        with open(path, "wb") as f:
            f.write(buf)


_TRANS = b"0" * 46 + b"1" + b"0" * 22 + b"1" + b"0" * 13 + b"1" + b"0" * 172


def solve() -> None:
    in_name = ""
    for name in _os.listdir(_IN_DIR):
        if name.endswith(".in"):
            in_name = name
            break
    if not in_name:
        return

    data = _read_all(f"{_IN_DIR}/{in_name}")
    if b"\r" in data:
        data = data.replace(b"\r", b"")

    trans = _TRANS
    find = data.find
    nl = find(10)
    t = int(data[:nl])
    pos = nl + 1
    out = []
    append = out.append
    to_str = str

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
        if (s - pos) // w == (e - pos) // w:
            lo, hi = (s, e) if s < e else (e, s)
            if find(35, lo, hi) == -1:
                append(to_str(hi - lo))
                pos = end
                continue

        walk = 0
        ps = -1
        pe = -1
        done = False
        while True:
            nb = -1
            cnt = 0
            p = s - 1
            if p != ps and data[p] > 35:
                nb = p
                cnt += 1
            p = s + 1
            if p != ps and data[p] > 35:
                nb = p
                cnt += 1
            p = s - w
            if p >= pos and p != ps and data[p] > 35:
                nb = p
                cnt += 1
            p = s + w
            if p < end and p != ps and data[p] > 35:
                nb = p
                cnt += 1
            if cnt != 1:
                if cnt == 0:
                    append("-1")
                    done = True
                break
            walk += 1
            ps = s
            s = nb
            if s == e:
                append(to_str(walk))
                done = True
                break
        if done:
            pos = end
            continue

        while True:
            nb = -1
            cnt = 0
            p = e - 1
            if p != pe and data[p] > 35:
                nb = p
                cnt += 1
            p = e + 1
            if p != pe and data[p] > 35:
                nb = p
                cnt += 1
            p = e - w
            if p >= pos and p != pe and data[p] > 35:
                nb = p
                cnt += 1
            p = e + w
            if p < end and p != pe and data[p] > 35:
                nb = p
                cnt += 1
            if cnt != 1:
                if cnt == 0:
                    append("-1")
                    done = True
                break
            walk += 1
            pe = e
            e = nb
            if e == s:
                append(to_str(walk))
                done = True
                break
        if done:
            pos = end
            continue

        sr, sc = divmod(s - pos, w)
        er, ec = divmod(e - pos, w)
        md = (sr - er if sr >= er else er - sr) + (sc - ec if sc >= ec else ec - sc)
        if md == 1:
            append(to_str(walk + 1))
            pos = end
            continue

        open_mask = int(data[pos:end].translate(trans), 2)
        f1 = 1 << (end - 1 - s)
        f2 = 1 << (end - 1 - e)
        rem = open_mask ^ f1 ^ f2
        if ps >= 0:
            rem &= ~(1 << (end - 1 - ps))
        if pe >= 0:
            rem &= ~(1 << (end - 1 - pe))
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
            steps = walk + (pre << 1)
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

    _write_all(f"{_OUT_DIR}/{in_name[:-3]}.out", ("\n".join(out) + "\n").encode())


solve()
