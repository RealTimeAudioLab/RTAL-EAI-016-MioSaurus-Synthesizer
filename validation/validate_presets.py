"""Validate the shipped RTAL MIOSAURUS V2 factory bank (Python 3, stdlib)."""
import argparse, math, struct, zipfile, zlib
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument('bank', nargs='?', default=str(Path(__file__).resolve().parents[1] / 'sdcard_content/RTAL_MIOSAURUS_SD_CARD_V1_0_0.zip'))
p.add_argument('--original', help='Optional original V1 SD ZIP to prove byte-preserving migration')
a = p.parse_args()
RANGES = [(0.0, 1.0), (0.0, 1.0), (0.05, 0.95), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.05, 0.95), (0.0, 1.0), (-12.0, 12.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.5, 4.0), (-1.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.001, 3.0), (0.001, 3.0), (0.0, 1.0), (0.001, 3.0), (0.001, 2.0), (0.001, 3.0), (0.0, 1.0), (0.001, 3.0), (0.0, 1.0), (-1.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 12.0), (0.0, 1.0), (0.0, 0.95), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 0.85), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0)]
REVERB = struct.pack('<4f', 0, .45, .42, .50)
with zipfile.ZipFile(a.bank) as z:
    assert z.testzip() is None
    paths = [f'RTAL_MIOSAURUS/PRESETS/P{i:03d}.rtal' for i in range(128)]
    assert sorted(n for n in z.namelist() if n.lower().endswith('.rtal')) == paths
    assert not any(n.rsplit('/',1)[-1] in ('LAST_SLOT.bin','MIDI_CFG.bin','MIDI_LEARN.bin') for n in z.namelist())
    names = set()
    for path in paths:
        d = z.read(path); data = d[16:]
        magic, version, header_size, size, crc = struct.unpack('<IHHII',d[:16])
        assert (magic,version,header_size,size,len(d)) == (0x4D494F50,2,16,240,256), path
        assert zlib.crc32(data) == crc, path
        name = data[:32].split(b'\0')[0]; assert name and name not in names; names.add(name)
        values = struct.unpack('<48f',data[32:224])
        assert all(math.isfinite(v) and lo-1e-6<=v<=hi+1e-6 for v,(lo,hi) in zip(values,RANGES)), path
        x = struct.unpack('<8B2f',data[224:]); assert x[0]<=1 and x[1]<=2 and x[2]<=1 and x[3]<=7 and x[4]<=7 and x[5]<=2 and all(0<=v<=1 for v in x[-2:]), path
        assert data[208:224] == REVERB, path
        if a.original:
            with zipfile.ZipFile(a.original) as old:
                before = old.read(path); assert struct.unpack('<IHHII',before[:16]) == (0x4D494F50,1,16,224,zlib.crc32(before[16:])), path
                assert before[16:] == data[:208]+data[224:], path
print('PASS: 128 V2 presets; CRC, range, names, flags, clean config, reverb defaults'+('; original payloads identical after removing appended fields' if a.original else ''))
