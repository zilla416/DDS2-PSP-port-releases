#!/usr/bin/env python3
"""All streamed tracks of DDS2 in one folder, for tools/at3_pcm.py and tools/tune_pack.py: the files of /soundat3, and the long sounds of the figures.

	python3 tools/battle_voices.py <the disc's files> <output folder, outside this repo>

A figure can have one long sound of its own. It is a track like the battle music, but it lies in the package of that figure's sounds: model/devil/05B_ms.LB, the part "AT3". The game plays it as it plays the jingles
(decomp/src/dds2/game/code_001EC868.c:9575). Only DDS2 needs this: its 194 are nowhere else on the disc (kb/flubs/F52-the-silent-enemies.md). DDS1's 193 are all
copies of files in /soundat3, so tools/player_data.py does without. The PSP finds a track by its bytes, not by its name.
The output is game data: it never goes into git.
"""
import sys
from pathlib import Path
from typing import Dict, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import game_files  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
PACKAGE = "_ms.lb"       # the end of such a package's name, in small letters
FRAME = 192              # bytes: the game takes these tracks for its middle format (decomp/src/dds2/game/code_001EC868.c:9576)


def tracks_in(data: bytes, name: str) -> Tuple[bytes, ...]:
	try:
		out = tuple(game_files.entry_data(e) for e in game_files.parse_archive(data).entries if e.extension == "AT3")
	except game_files.FileError as e:
		raise ValueError(f"{name}: {e}") from e
	if any(not t or len(t) % FRAME for t in out):
		raise ValueError(f"{name}: a track that is not a number of whole frames")
	return out


def gather(disc: Path, out: Path) -> Tuple[int, int]:
	"""Returns how many files came from /soundat3 and how many from the packages."""
	out = Path(out).resolve()
	if REPO == out or REPO in out.parents:
		raise ValueError(f"{out} is in the repo: game data stays outside")
	found: Dict[str, bytes] = {}

	def add(stem: str, data: bytes) -> None:
		if found.setdefault(stem.lower(), data) != data:
			raise ValueError(f"two tracks with the name {stem}")
		names[stem.lower()] = stem

	names: Dict[str, str] = {}
	music = next((p for p in sorted(Path(disc).iterdir()) if p.name.lower() == "soundat3"), None)
	files = sorted(p for p in music.iterdir() if p.suffix.lower() == ".at3") if music else []
	if not files:
		raise ValueError(f"no soundat3 with music in {disc}")
	for p in files:
		add(p.stem, p.read_bytes())
	for p in sorted(p for p in Path(disc).rglob("*") if p.name.lower().endswith(PACKAGE)):
		for n, track in enumerate(tracks_in(p.read_bytes(), p.name)):
			add(p.stem + (f"_{n}" if n else ""), track)
	out.mkdir(parents=True, exist_ok=True)
	for p in out.glob("*.at3"):
		p.unlink()
	for key, data in found.items():
		(out / f"{names[key]}.at3").write_bytes(data)
	return len(files), len(found) - len(files)


def main() -> int:
	if len(sys.argv) != 3:
		print(__doc__)
		return 2
	try:
		print("%d tracks of /soundat3, %d voices" % gather(Path(sys.argv[1]), Path(sys.argv[2])))
	except (OSError, ValueError) as e:
		print(f"battle_voices: {e}", file=sys.stderr)
		return 1
	return 0


if __name__ == "__main__":
	sys.exit(main())
