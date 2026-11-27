# Bloodborne Debian launcher

Unofficial Debian 13/Linux compatibility work for running a user's own Bloodborne dump with a native launcher and Vulkan renderer. This repository contains no game data, keys, saves, or copyrighted assets.

## Origin

This checkout started from [Jgamrot's Bloodborne PC project](https://github.com/Jgamrot/yharnam-pc), on its `windows` branch. That project is based on Supermedo's Windows port and ultimately on [deadinside28's original bbport](https://github.com/deadinside28/bloodborne_pc). This is a Linux adaptation of that source; it is not a direct fork of [Mrsuss60's Windows port](https://github.com/Mrsuss60/bloodborne_pc_windows_port), nor an official FromSoftware or Sony project.

Local changes add Debian/Linux build support, fix source and link errors encountered on Debian 13, add native launcher scripts, and translate the launcher interface into French. The upstream Windows launcher remains in the source tree.

## Requirements

- Debian 13, a 64-bit x86 processor, and a Vulkan 1.3 capable GPU with its working Vulkan driver.
- Your own decrypted Bloodborne CUSA03173 version 1.09 dump, with `eboot.bin` directly inside its folder.
- Build and launcher prerequisites:

  ```sh
  sudo apt install build-essential cmake ninja-build pkg-config git python3 python3-gi \
    gir1.2-gtk-4.0 gir1.2-adw-1 libvulkan-dev libx11-dev libxxhash-dev \
    libboost-dev libvulkan-memory-allocator-dev
  ```

## Setup and launch

Clone this repository with its submodules, put the game folder next to it, and run the one-time dependency setup:

```sh
git clone --recurse-submodules git@gitlab.com:THEFLO001/bloodborne-debian-launcher.git
cd bloodborne-debian-launcher
bash setup-debian.sh
```

The dependency setup downloads Debian packages into ignored `out/` build directories; it does not install them system-wide. By default, the game folder is expected at `../game`. Override it with `BB_GAME_DIR=/path/to/game` if needed.

Open the graphical launcher:

```sh
./launcher-debian.sh
```

Or build and start the game directly:

```sh
./run-debian.sh
```

The launcher settings are saved in `~/.config/bbport-launcher/settings.json`; game graphics settings are in `data/bbport.ini`. Generated files, dependency packages, and game data are ignored by Git.

## Project status

The launcher and game startup have been verified on Debian 13 with an NVIDIA GTX 1050 Ti (4 GB VRAM). Performance depends on the GPU and driver; this test system reached roughly 23 FPS in a gameplay scene at 1920×1080 output with FSR 3. The source is a community compatibility project and may need additional work for other GPUs or systems.

## License

See [LICENSE](LICENSE). Third-party component licenses are in `licenses/` and alongside their source code.
