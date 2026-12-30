"""Checks that the clips are valid MIDI files and that a seed is repeatable."""
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import snipe  # noqa: E402


def read_notes(data):
    """Read one single-track MIDI file. Return (tick, on, note, velocity) rows."""
    assert data[:8] == b"MThd\x00\x00\x00\x06"
    kind, tracks, division = struct.unpack(">HHH", data[8:14])
    assert (kind, tracks, division) == (0, 1, 480) and data[14:18] == b"MTrk"
    assert struct.unpack(">I", data[18:22])[0] == len(data) - 22
    at, tick, rows, ended = 22, 0, [], False

    def number():
        nonlocal at
        value = 0
        while True:
            byte = data[at]
            at += 1
            value = value << 7 | byte & 0x7F
            if byte < 0x80:
                return value

    while at < len(data):
        assert not ended
        tick += number()
        status = data[at]
        at += 1
        if status == 0xFF:
            ended = data[at] == 0x2F
            at += 1
            size = number()
            at += size
        else:
            assert status >> 4 in (8, 9)
            note, velocity = data[at], data[at + 1]
            at += 2
            assert note < 128 and velocity < 128
            rows.append((tick, status >> 4 == 9 and velocity > 0, note, velocity))
    assert ended
    return rows


class Clips(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        for name, seed in (("a", "1969"), ("b", "1969"), ("c", "8086")):
            snipe.main(["--out", str(Path(cls.temp.name, name)), "--seed", seed])

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def files(self, name):
        root = Path(self.temp.name, name)
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}

    def test_same_seed_repeats_and_another_differs(self):
        self.assertEqual(self.files("a"), self.files("b"))
        self.assertNotEqual(self.files("a"), self.files("c"))

    def test_every_clip_is_valid_and_every_note_ends(self):
        clips = {n: d for n, d in self.files("a").items() if n.endswith(".mid")}
        self.assertEqual(len(clips), 23)
        for name, data in clips.items():
            with self.subTest(clip=name):
                rows = read_notes(data)
                self.assertTrue(rows)
                self.assertEqual(sum(1 if r[1] else -1 for r in rows), 0)

    def test_disorder_measure(self):
        order = list(range(16))
        self.assertEqual(snipe.kendall_tau(order), 0)
        self.assertEqual(snipe.kendall_tau(order[::-1]), 1)


if __name__ == "__main__":
    unittest.main()
