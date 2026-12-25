"""Checks and previews Minecraft mod textures. Plain Python, no PIL.

  python tools/texture_check.py                       check new and changed textures (git)
  python tools/texture_check.py FILE_OR_FOLDER ...    check these
  python tools/texture_check.py --sheet OUT.png F ... preview: 1x, 8x, grey 8x, 3x3 tiled
  python tools/texture_check.py --wall OUT.png F ...  a 12x8 wall of these looks mixed at random
  python tools/texture_check.py --compare OUT.png [F ...]   before and after, against the last commit
  python tools/texture_check.py --duplicates          identical files under other names
  python tools/texture_check.py --vanilla JAR         grain of vanilla's textures, to tune LIMITS
  python tools/texture_check.py --hook                for the Claude Code Stop hook

Grain = percent of pixels that differ by STEP or more in brightness from all four neighbours.
A seam is only a note: it matters on a full block, not on a texture that dresses a small model part.
tools/texture_accepted.txt lists what the user agreed to keep: a path or pattern, then the reason.
"""
import collections
import fnmatch
import json
import random
import statistics
import struct
import subprocess
import sys
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TEXTURES = '/textures/'
STEP = 16
LIMITS = [('item/', 30), ('block/', 10)]
ORE_LIMIT = 15
BIG_OK = ()
SEAM = 8
ACCEPTED = ROOT / 'tools' / 'texture_accepted.txt'


def read_png(path=None, data=None):
    if data is None:
        with open(path, 'rb') as f:
            data = f.read()
    assert data[:8] == b'\x89PNG\r\n\x1a\n', path
    pos, idat, palette, trns = 8, b'', None, None
    width = height = depth = ctype = interlace = None
    while pos < len(data):
        length, tag = struct.unpack('>I4s', data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if tag == b'IHDR':
            width, height, depth, ctype, _, _, interlace = struct.unpack('>IIBBBBB', body)
        elif tag == b'PLTE':
            palette = [tuple(body[i:i + 3]) for i in range(0, len(body), 3)]
        elif tag == b'tRNS':
            trns = body
        elif tag == b'IDAT':
            idat += body
        elif tag == b'IEND':
            break
    assert interlace == 0 and (depth == 8 or ctype == 3), (path, depth, interlace)
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    raw = zlib.decompress(idat)
    stride = (width * channels * depth + 7) // 8
    bpp = max(1, channels * depth // 8)
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(height):
        ftype, line = raw[i], bytearray(raw[i + 1:i + 1 + stride])
        i += 1 + stride
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if ftype == 1:
                line[x] = (line[x] + a) & 255
            elif ftype == 2:
                line[x] = (line[x] + b) & 255
            elif ftype == 3:
                line[x] = (line[x] + (a + b) // 2) & 255
            elif ftype == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        prev = line
        row = []
        for x in range(width):
            if depth < 8:
                bit = x * depth
                idx = (line[bit // 8] >> (8 - depth - bit % 8)) & ((1 << depth) - 1)
                alpha = trns[idx] if trns is not None and idx < len(trns) else 255
                row.append(palette[idx] + (alpha,))
                continue
            px = line[x * channels:(x + 1) * channels]
            if ctype == 6:
                row.append(tuple(px))
            elif ctype == 2:
                row.append(tuple(px) + (255,))
            elif ctype == 0:
                row.append((px[0], px[0], px[0], 255))
            elif ctype == 4:
                row.append((px[0], px[0], px[0], px[1]))
            else:
                idx = px[0]
                alpha = trns[idx] if trns is not None and idx < len(trns) else 255
                row.append(palette[idx] + (alpha,))
        rows.append(row)
    return rows


def luma(p):
    return .3 * p[0] + .59 * p[1] + .11 * p[2]


def grain(px):
    h, w = len(px), len(px[0])
    solid = lone = 0
    for y in range(h):
        for x in range(w):
            if px[y][x][3] <= 8:
                continue
            solid += 1
            near = [px[(y + b) % h][(x + a) % w] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            if all(n[3] > 8 and abs(luma(n) - luma(px[y][x])) >= STEP for n in near):
                lone += 1
    return 100 * lone / solid if solid else 0


def short(path):
    return path.as_posix().split(TEXTURES)[-1]


def accepted():
    if not ACCEPTED.exists():
        return []
    lines = [r.split('#')[0].split() for r in ACCEPTED.read_text(encoding='utf-8').splitlines()]
    return [r[0] for r in lines if r]


def seam(px, name):
    if len(px) != 16 or len(px[0]) != 16 or any(p[3] < 255 for r in px for p in r):
        return None
    rows = [[luma(p) for p in r] for r in px]
    out = []
    for way, g in (('left to right', list(zip(*rows))), ('top to bottom', rows)):
        if way == 'top to bottom' and '_side' in name:
            continue
        step = [statistics.mean(abs(a - b) for a, b in zip(g[i], g[(i + 1) % 16])) for i in range(16)]
        if step[15] - max(step[:15]) > SEAM:
            out.append(way)
    return 'seam ' + ' and '.join(out) if out else None


def problems(path):
    name = short(path)
    if not name.startswith(('block/', 'item/')):
        return []
    px = read_png(path)
    h, w = len(px), len(px[0])
    strip = path.with_name(path.name + '.mcmeta').exists()
    if name.startswith(BIG_OK) and w > 32:
        return [] if h % 16 == 0 and w % 16 == 0 else [f'size {w}x{h}, not a multiple of 16']
    out = []
    if w not in (16, 32) or (h != w and not strip):
        out.append(f'size {w}x{h}, expected 16x16')
    if w <= 32:
        limit = ORE_LIMIT if '_ore' in name else next(v for k, v in LIMITS if name.startswith(k))
        g = max(grain(px[i:i + w]) for i in range(0, h, w))
        if g > limit:
            out.append(f'grain {g:.0f}% (limit {limit}%)')
    return out


def changed():
    raw = subprocess.run(['git', 'status', '--porcelain', '-z', '-uall', '--no-renames'],
                         cwd=ROOT, capture_output=True, check=True).stdout
    files = [ROOT / e[3:].decode('utf-8') for e in raw.split(b'\0') if e]
    return [f for f in files if f.suffix == '.png' and TEXTURES in f.as_posix() and f.is_file()]


def expand(args):
    files = []
    for a in map(Path, args):
        if not a.exists():
            sys.exit(f'not found: {a}')
        files += sorted(a.rglob('*.png')) if a.is_dir() else [a]
    return [f.resolve() for f in files]


def report(files):
    keep, bad, skipped = accepted(), [], 0
    for f in files:
        p = problems(f)
        if p and any(fnmatch.fnmatch(short(f), k) for k in keep):
            skipped += 1
        elif p:
            bad.append(f'{short(f)}: {"; ".join(p)}')
    return bad, skipped


def hook():
    if json.load(sys.stdin).get('stop_hook_active'):
        return 0
    lines, _ = report(changed())
    if not lines:
        return 0
    print('Textures that fail tools/texture_check.py (skill mod-texture). Fix them, or ask the user whether they stay '
          'and add them to tools/texture_accepted.txt with the reason:\n' + '\n'.join(lines[:30])
          + (f'\n... and {len(lines) - 30} more' if len(lines) > 30 else ''), file=sys.stderr)
    return 2


def duplicates():
    same = collections.defaultdict(list)
    for f in expand([ROOT / 'src' / 'main' / 'resources']):
        same[f.read_bytes()].append(short(f))
    groups = [v for v in same.values() if len(v) > 1]
    print('\n'.join(' = '.join(v) for v in groups))
    print(f'{len(groups)} groups, {sum(len(v) - 1 for v in groups)} spare files')


def compare(out, files):
    pairs = []
    for f in files or changed():
        old = subprocess.run(['git', 'show', 'HEAD:' + f.relative_to(ROOT).as_posix()], cwd=ROOT, capture_output=True)
        px = read_png(f)
        if not old.returncode and len(px) == len(px[0]) <= 64:
            pairs += [(short(f) + ' before', read_png(short(f), old.stdout)), (short(f) + ' after', px)]
    if not pairs:
        sys.exit('nothing to compare')
    draw(out, pairs)


def sheet(out, files):
    items = []
    for f in files:
        px = read_png(f)
        px = px[:len(px[0])]
        if len(px[0]) > 64 or len(px) != len(px[0]):
            sys.exit(f'{f.name}: only square textures up to 64 px')
        items.append((f.stem, px))
    draw(out, items)


def save(out, rows):
    raw = b''.join(b'\0' + bytes(c for p in r for c in p) for r in rows)

    def chunk(tag, body):
        return struct.pack('>I', len(body)) + tag + body + struct.pack('>I', zlib.crc32(tag + body))
    Path(out).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', len(rows[0]), len(rows), 8, 2, 0, 0, 0))
                          + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))


def wall(out, files):
    looks = [read_png(f) for f in files]
    size = len(looks[0])
    if any(len(p) != size or len(p[0]) != size for p in looks):
        sys.exit('all looks must be square and of one size')
    rnd = random.Random(7)
    pick = [[rnd.choice(looks) for _ in range(12)] for _ in range(8)]
    k = max(1, 64 // size)
    save(out, [[pick[y // (size * k)][x // (size * k)][y // k % size][x // k % size][:3] for x in range(12 * size * k)]
               for y in range(8 * size * k)])


def draw(out, items):
    back, gap, rows, tiles = (139, 139, 139), 8, [], []
    for _, px in items:
        w = len(px)
        flat = [[tuple((c * p[3] + b * (255 - p[3])) // 255 for c, b in zip(p, back)) for p in r] for r in px]
        grey = [[(int(luma(p)),) * 3 for p in r] for r in flat]
        big = max(1, 128 // w)

        def zoom(img, k, n=1):
            return [[img[y // k % w][x // k % w] for x in range(w * k * n)] for y in range(w * k * n)]
        parts = [zoom(flat, 1), zoom(flat, big), zoom(grey, big), zoom(flat, max(1, 48 // w), 3)]
        high = max(map(len, parts))
        tiles.append([sum((p[y] + [back] * gap if y < len(p) else [back] * (len(p[0]) + gap) for p in parts), [])
                      for y in range(high)])
    wide = max(len(t[0]) for t in tiles)
    for i in range(0, len(tiles), 2):
        pair = tiles[i:i + 2]
        for y in range(max(map(len, pair))):
            line = []
            for t in pair:
                line += (t[y] if y < len(t) else []) + [back] * (wide - (len(t[y]) if y < len(t) else 0))
            rows.append(line + [back] * (2 * wide - len(line)))
        rows += [[back] * 2 * wide] * gap
    save(out, rows)
    print('left to right, top to bottom:', ', '.join(n for n, _ in items))


def vanilla(jar):
    with zipfile.ZipFile(jar) as z:
        for kind in ('block', 'item'):
            vals = []
            for n in z.namelist():
                if n.startswith(f'assets/minecraft/textures/{kind}/') and n.endswith('.png'):
                    try:
                        px = read_png(n, z.read(n))
                    except (AssertionError, KeyError):
                        continue
                    w = len(px[0])
                    vals.append((grain(px[:w]), n.rsplit('/', 1)[1]))
            if not vals:
                sys.exit(f'no vanilla {kind} textures in this jar')
            vals.sort()
            q = statistics.quantiles([v for v, _ in vals], n=20)
            print(f'{kind}: {len(vals)} textures, grain median {q[9]:.0f}%, 90th percentile {q[17]:.0f}%, '
                  f'95th {q[18]:.0f}%; grainiest: ' + ', '.join(f'{n} {v:.0f}%' for v, n in vals[-5:]))


def main(args):
    if args[:1] == ['--hook']:
        return hook()
    if args[:1] == ['--sheet'] and len(args) > 2:
        return sheet(args[1], expand(args[2:]))
    if args[:1] == ['--wall'] and len(args) > 2:
        return wall(args[1], expand(args[2:]))
    if args[:1] == ['--compare'] and len(args) > 1:
        return compare(args[1], expand(args[2:]))
    if args == ['--duplicates']:
        return duplicates()
    if args[:1] == ['--vanilla'] and len(args) == 2:
        return vanilla(args[1])
    if args and args[0].startswith('--'):
        sys.exit(__doc__)
    files = expand(args) if args else changed()
    lines, skipped = report(files)
    notes = [f'{short(f)}: {n}' for f in files if short(f).startswith('block/') for n in [seam(read_png(f), short(f))] if n]
    print('\n'.join(lines + ['look: ' + n for n in notes]
                    + [f'{len(files)} checked, {len(lines)} with problems, {skipped} accepted, {len(notes)} to look at']))
    return 1 if lines else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
