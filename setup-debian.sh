#!/usr/bin/env bash
# Prepare local, unprivileged build dependencies on Debian 13.
set -euo pipefail
PORT_DIR=$(cd -- "$(dirname -- "$0")" && pwd)
DEBS="$PORT_DIR/out/debs"
DEPS="$PORT_DIR/out/deps"
HEADERS="$PORT_DIR/out/vulkan-headers"
mkdir -p "$DEBS" "$DEPS"

packages=(
    glslang-tools libfmt-dev robin-map-dev libzydis-dev libzydis4.1
    libzycore-dev libzycore1.5 nlohmann-json3-dev
    libprotobuf-dev libprotobuf32t64 libprotoc32t64 protobuf-compiler
    libavcodec-dev libavcodec61 libavformat-dev libavformat61
    libavutil-dev libavutil59 libswscale-dev libswscale8
    libswresample-dev libswresample5 libsdl3-dev libsdl3-0
    libminiupnpc-dev libminiupnpc18
)

cd "$DEBS"
apt-get download "${packages[@]}"
for package in ./*.deb; do
    dpkg-deb -x "$package" "$DEPS"
done

# SDL's shared library supplies its optional dependencies at runtime. Avoid
# asking pkg-config to locate every optional SDL development package locally.
sdl_pc="$DEPS/usr/lib/$(dpkg-architecture -qDEB_HOST_MULTIARCH)/pkgconfig/sdl3.pc"
if [[ -f $sdl_pc ]]; then
    sed -i '/^Requires\.private:/d' "$sdl_pc"
fi

# Match the Vulkan-Headers revision used to build and verify this port.
if [[ ! -d $HEADERS/.git ]]; then
    git init "$HEADERS"
    git -C "$HEADERS" remote add origin https://github.com/KhronosGroup/Vulkan-Headers.git
fi
git -C "$HEADERS" fetch --depth=1 origin d277a0a3cda9c682708c93279f0c72cd6b0ae3f3
git -C "$HEADERS" checkout --detach FETCH_HEAD

git -C "$PORT_DIR" submodule update --init --recursive
printf 'Debian dependencies prepared under %s/out/.\n' "$PORT_DIR"
