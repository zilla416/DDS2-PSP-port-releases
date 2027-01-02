# DDS2 PSP port: public test builds

Builds of the PSP port of Digital Devil Saga 2 (dds2). The latest build is on the [Releases](../../releases) page.

This repo holds the program and the scripts that make its data. The game is not in it: no disc image, no saves, and none of the music and movies that the game plays. You make those yourself from your own disc, and they stay on your memory card. Even the program is not whole without your disc: the tables of the game's own executable are left out, and the script puts them back from your image. One thing in the download is Atlus's: what you see and hear in the PSP's menu. That is the icon, a film of 15 seconds, the background, and 15 seconds of music.

⚠️ This is an early test build. You can walk, fight, watch scenes and save, and it has sound and films. Some moments with many light effects are still slow, and nobody has played it through yet. Expect glitches, and save often.

Megaten Vita Ports Discord server: https://discord.gg/TGetAmNaHE

The first game has its own page: https://github.com/zilla416/DDS-PSP-port-releases

## What you need

- **A PSP with 64 MB of memory:** PSP-2000, PSP-3000, PSP Go or PSP Street. The PSP-1000 has 32 MB, the game does not fit. So far this game was tried on a **PSP Go** only. If you have another model, your report is worth a lot.
- **Custom firmware.** Tried with ARK-5 only. Its setting **Use Extra Memory** must not be Off. Default is right.
- **4.5 GB free on the memory card.**
- Your own disc image of **Digital Devil Saga 2 (USA)**, a plain `.iso` (SLUS-21152). Other regions and the first game are refused.
- On a PC: Python 3.9 or newer (python.org), numpy (`pip install numpy`) and ffmpeg, a full build. On Windows: `winget install Gyan.FFmpeg`, then open a new command window. About 10 GB of free space while it works.

## Setting up the game

1. Download the newest `dds2_psp*.zip` from [Releases](../../releases) and unpack it.
2. In that folder:

```
python tools/player_data_dds2.py --iso "D:\Games\Digital Devil Saga 2 (USA).iso"
```

It makes everything from your image: the rooms and people in a form the PSP can draw, the music, the films, a smaller disc image and the program. It took 40 minutes on our PC. You may stop it, the next run goes on where it was. `--skip-films` leaves the films out, and the game then skips them.

3. It writes a folder `dds2_psp` next to the image. Connect the PSP over USB and copy the folder `PSP` in it to the root of the memory card. The card should then hold:

```
PSP/GAME/DDS2PORT/EBOOT.PBP       the program
PSP/GAME/DDS2PORT/dds2.iso        the smaller disc image
PSP/GAME/DDS2PORT/rooms.shelf     rooms
PSP/GAME/DDS2PORT/people4.shelf   people, demons and spells
PSP/GAME/DDS2PORT/tunes.pack      music
PSP/GAME/DDS2PORT/films/          films
PSP/GAME/DDS2PORT/play.cfg        settings
PSP/GAME/DDS2PORT/runs.txt        the start list
PSP/GAME/DDS2PORT/splash.pack     the start screen with the credits. Without it the game does not start
PSP/GAME/DDS2PORT/saves/          your saves
```

4. Start **DDS2 PSP port** from the PSP's Game menu.

## Your save of the first game

A NEW GAME can take over a finished save of the first game, as on the PS2. The PSP port of the first game has to lie beside this one on the card. The game then looks in `PSP/GAME/DDS1PORT/saves`. It only reads there.

## Updating to a new build

You do not make everything again. With the game on your memory card already:

1. Unpack the new zip and connect the PSP over USB.
2. In the new folder, with the letter of your memory card in place of `H:`

```
python tools/player_data_dds2.py --iso "D:\Games\Digital Devil Saga 2 (USA).iso" --update H:\
```

It writes the new program onto the card, which takes seconds. Your saves stay. It reads the original `.iso` for that, so keep it. You may delete the folder `dds2_psp` on your PC.

- Did you change something in `play.cfg`? Your old one is then on the card as `play_old.cfg`.
- Sometimes a new build needs other rooms, music or films. Then the command says so and changes nothing. Run it once without `--update` and copy the folder `PSP` to the card, as the first time. Is `dds2_psp` still on your PC? Then it only makes again what changed.
- Copy `PSP/GAME/DDS2PORT/saves` somewhere safe now and then, all the same.

## Good to know

- HOME ends the game.
- It says "The start failed"? Most likely your files are fine, but the PSP kept half of its memory. In ARK-5 open the custom firmware settings in the PSP's menu, set **Use Extra Memory** to **Default** and restart the PSP. In the file `PSP/SAVEDATA/ARK_01234/SETTINGS.TXT` that is the line `always, highmem, on`. Another firmware: look for a setting like "extra RAM" or "high memory".
- The PSP hangs in a film? Start the game and hold **R** until the logos come: then there are no films.
- Trouble with the voices? Open `play.cfg` on the card and change `speech 1` to `speech 0`.
- Do not let the PSP go to sleep while a film runs.

## Support development for the SMT Vita ports: https://ko-fi.com/zilla416  ❤️

## Reporting a problem

- In https://discord.gg/TGetAmNaHE #feedback say that it is about **DDS2 on the PSP**, what happened and where in the game, which PSP you have, which custom firmware, and which build (the release name, for example `psp1`).
- Copy the newest `log_*.txt` from `PSP/GAME/DDS2PORT` and send it, and `crash_*.txt` if there is one. Each start writes a log of its own. You may delete old ones.
- A photo of the screen helps.
- Something flickers or looks wrong for a moment? Hold **L** and **R** and press **SELECT**. The game waits a moment and keeps six pictures in a row on the card. Send the new `shot_*.raw` files with the log.

## Other people's work

See [THIRD_PARTY.md](THIRD_PARTY.md).
