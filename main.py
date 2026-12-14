try:
    import posix as _os

    _env = _os.environ
    _IN_DIR = (_env.get(b"MAKEFUN_INPUT_DIR") or b"/input").decode()
    _OUT_DIR = (_env.get(b"MAKEFUN_OUTPUT_DIR") or b"/output").decode()
except ImportError:
    import nt as _os

    _env = _os.environ
    _IN_DIR = _env.get("MAKEFUN_INPUT_DIR") or "/input"
    _OUT_DIR = _env.get("MAKEFUN_OUTPUT_DIR") or "/output"

_TRANS = b"0" * 46 + b"1" + b"0" * 22 + b"1" + b"0" * 13 + b"1" + b"0" * 172


def solve() -> None:
    in_name = ""
    for name in _os.listdir(_IN_DIR):
        if name.endswith(".in"):
            in_name = name
            break
    if not in_name:
        return

    with open(f"{_IN_DIR}/{in_name}", "rb") as f:
        data = f.read()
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

        s_idx = find(83, pos, end)
        e_idx = find(69, pos, end)
        sr, sc = divmod(s_idx - pos, w)
        er, ec = divmod(e_idx - pos, w)
        md = (sr - er if sr >= er else er - sr) + (sc - ec if sc >= ec else ec - sc)
        if md == 1:
            append("1")
            pos = end
            continue

        open_mask = int(data[pos:end].translate(trans), 2)
        f1 = 1 << (end - 1 - s_idx)
        f2 = 1 << (end - 1 - e_idx)
        rem = open_mask ^ f1 ^ f2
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

    with open(f"{_OUT_DIR}/{in_name[:-3]}.out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


solve()
