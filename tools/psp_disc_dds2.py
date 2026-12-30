#!/usr/bin/env python3
"""The small disc image of DDS2 for the PSP. The same work as tools/psp_disc.py, with DDS2's films.

	python3 tools/psp_disc_dds2.py <the owner's DDS2 image.iso> <output.iso, outside this repo> [--add 'MOVIE/E602*' ...]

Why a file of its own: tools/player_data.py makes a tester's image anew when psp_disc.py changes, and that is 1.7 GB to copy to the card again. So psp_disc.py stays as it is.
DDS2 names its first films in its table of films (0x003E54B8: ds2_logo.ipu, 0x003E54D0: sun_all1.ipu, 0x003E54E8: title.IPS; the split's data.data.s). They lie in MOVIE3, as the
film of a lost battle does.
"""
import sys
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
import psp_disc  # noqa: E402

EXECUTABLE = "SLUS_211.52;1"
KEEP = ("DDS3.DDT;1", "DDS3.IMG;1", "MOVIE3/DS2_LOGO.IPU;1", "MOVIE3/SUN_ALL1.IPU;1", "MOVIE3/TITLE.IPS;1", "MOVIE3/G_OVER.IPS;1")


def make(source: Path, target: Path, add: Sequence[str] = ()) -> int:
	if EXECUTABLE not in psp_disc.list_files(source):
		raise ValueError(f"{source} is not DDS2 (USA): it has no {EXECUTABLE}")
	before, psp_disc.KEEP = psp_disc.KEEP, KEEP
	try:
		return psp_disc.make(source, target, add)
	finally:
		psp_disc.KEEP = before


def main() -> int:
	args = sys.argv[1:]
	add = args[args.index("--add") + 1:] if "--add" in args else []
	names = args[:args.index("--add")] if "--add" in args else args
	if len(names) != 2:
		print(__doc__)
		return 2
	try:
		print(f"{names[1]}: {make(Path(names[0]), Path(names[1]), add)} bytes")
	except (OSError, ValueError) as e:
		print(f"psp_disc_dds2: {e}", file=sys.stderr)
		return 1
	return 0


if __name__ == "__main__":
	sys.exit(main())
