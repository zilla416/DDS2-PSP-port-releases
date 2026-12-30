#!/usr/bin/env python3
"""Everything the PSP needs, made from your own disc image of Digital Devil Saga 2 (USA), in one command.

  python tools/player_data_dds2.py --iso "D:\\Games\\Digital Devil Saga 2 (USA).iso"

It writes a folder dds2_psp next to the image. Copy the folder PSP in it to the root of your memory card.

A new build, with the game on your memory card already (H: is the card here):

  python tools/player_data_dds2.py --iso "D:\\Games\\Digital Devil Saga 2 (USA).iso" --update H:\\

It writes the new program onto the card. Your saves stay, and you do not need the folder dds2_psp for it. Does a new build need other rooms, music or films? Then it says so and changes nothing.

What it makes, in PSP/GAME/DDS2PORT:
  rooms.shelf, people4.shelf  the rooms, people and spells in a form the PSP's graphics chip reads (pack_all.py, pack_shelf.py)
  tunes.pack                  the streamed music and the fighters' long sounds, for the PSP's sound chip (battle_voices.py, at3_pcm.py, tune_pack.py)
  films/                      the films for the PSP's own video part (film_pack.py)
  dds2.iso                    your image without what the PSP does not use: a memory card takes no file of 4 GB (psp_disc_dds2.py)
  EBOOT.PBP                   the program: program.part and the tables of the game's own executable, from your image (program_part.py)
Needs Python 3.9 or newer, numpy (pip install numpy), ffmpeg (a full build), and about 10 GB of free space while it works.
"""
# The work is that of player_data.py. Here are only DDS2's names, and the two steps that differ. Its names go into that module for the time of one command, as psp_disc_dds2.py does with psp_disc.py.
from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Optional, Sequence, Tuple

for _folder in (str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)):
	if _folder not in sys.path:
		sys.path.insert(0, _folder)
from tools import player_data as pd  # noqa: E402
import at3_pcm  # noqa: E402
import battle_voices  # noqa: E402
import psp_disc_dds2  # noqa: E402
import tune_pack  # noqa: E402

FOLDER, SMALL, OUT = "DDS2PORT", "dds2.iso", "dds2_psp"
GAME = "Digital Devil Saga 2 (USA), SLUS-21152"
EXECUTABLE = psp_disc_dds2.EXECUTABLE
ADD: Tuple[str, ...] = ()        # the image the PSP Go ran with has the films of the start and of a lost battle, and no other
TAKEN = (".at3", battle_voices.PACKAGE)
ROOM = 10 * 10**9                # bytes: 4.1 GB for the card (measured, 2026-12-30), and the work folder beside it
STEPS = (
	(pd.STEPS[0][0], (SMALL,), ("psp_disc.py", "psp_disc_dds2.py")),
	pd.STEPS[1],
	(pd.STEPS[2][0], pd.STEPS[2][1], (*pd.STEPS[2][2], "battle_voices.py", "game_files.py")),
	pd.STEPS[3])
OLD: Dict[str, str] = {}         # every DDS2 build leaves its note on the card
SAME: Dict[str, Tuple[str, ...]] = {}


def make_small(iso: Path, target: Path) -> None:
	psp_disc_dds2.make(iso, target, ADD)


def make_tunes(work: Path, game: Path, ffmpeg: str) -> None:
	"""DDS2's fighters have long sounds in their own packages, which are nowhere else on the disc (kb/flubs/F52-the-silent-enemies.md)."""
	files, voices = battle_voices.gather(work / "disc", work / "music")
	at3_pcm.convert(work / "music", work / "pcm", at3_pcm.ffmpeg_decoder(ffmpeg))
	print(f"  {tune_pack.write(work / 'music', work / 'pcm', game / 'tunes.pack')} tracks, {voices} of them out of the fighters' files")


OURS = ("FOLDER", "SMALL", "OUT", "GAME", "EXECUTABLE", "ADD", "TAKEN", "ROOM", "STEPS", "OLD", "SAME", "make_small", "make_tunes", "__doc__")


def main(argv: Optional[Sequence[str]] = None) -> int:
	before = {name: getattr(pd, name) for name in OURS}
	try:
		for name in OURS:
			setattr(pd, name, globals()[name])
		return pd.main(argv)
	finally:
		for name, value in before.items():
			setattr(pd, name, value)


if __name__ == "__main__":
	sys.exit(main())
