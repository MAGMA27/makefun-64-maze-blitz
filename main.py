import os


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_name = ""
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if not in_name:
        return

    with open(f"{in_dir}/{in_name}", "rb") as f:
        data = f.read()
    if b"\r" in data:
        data = data.replace(b"\r", b"")

    tbl = bytearray(b"0" * 256)
    tbl[46] = 49  # '.'
    tbl[83] = 49  # 'S'
    tbl[69] = 49  # 'E'
    trans = bytes(tbl)

    nl = data.find(10)
    t = int(data[:nl])
    pos = nl + 1
    out: list[str] = []
    append = out.append
    find = data.find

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
        diff = s_idx - e_idx
        if diff == 1 or diff == -1 or diff == w or diff == -w:
            append("1")
            pos = end
            continue

        open_mask = int(data[pos:end].translate(trans), 2)
        f1 = 1 << (end - 1 - s_idx)
        f2 = 1 << (end - 1 - e_idx)
        rem = open_mask ^ f1 ^ f2
        steps = 0

        while True:
            nxt = (f1 << 1) | (f1 >> 1) | (f1 << w) | (f1 >> w)
            steps += 1
            if nxt & f2:
                append(str(steps))
                break
            f1 = nxt & rem
            if not f1:
                append("-1")
                break
            rem ^= f1

            nxt = (f2 << 1) | (f2 >> 1) | (f2 << w) | (f2 >> w)
            steps += 1
            if nxt & f1:
                append(str(steps))
                break
            f2 = nxt & rem
            if not f2:
                append("-1")
                break
            rem ^= f2

        pos = end

    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/{in_name[:-3]}.out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    solve()
