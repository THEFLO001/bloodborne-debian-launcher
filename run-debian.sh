#!/usr/bin/env bash
# Native Debian launcher using the game dump beside this source tree.
set -euo pipefail
PORT_DIR=$(cd -- "$(dirname -- "$0")" && pwd)
DEPS="$PORT_DIR/out/deps"

# These development packages are unpacked locally so the port can build without root access.
export PATH="$DEPS/usr/bin:$PATH"
export PKG_CONFIG_PATH="$DEPS/usr/lib/x86_64-linux-gnu/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
export PKG_CONFIG_SYSROOT_DIR="$DEPS"
export CMAKE_PREFIX_PATH="$DEPS/usr${CMAKE_PREFIX_PATH:+:$CMAKE_PREFIX_PATH}"
export Protobuf_ROOT="$DEPS/usr"
export LIBRARY_PATH="$DEPS/usr/lib/x86_64-linux-gnu${LIBRARY_PATH:+:$LIBRARY_PATH}"
export LD_LIBRARY_PATH="$DEPS/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export VK_DRIVER_FILES="${VK_DRIVER_FILES:-/usr/share/vulkan/icd.d/nvidia_icd.json}"
export BB_VULKAN_HEADERS_DIR="${BB_VULKAN_HEADERS_DIR:-$PORT_DIR/out/vulkan-headers}"

export BB_GAME_DIR="${BB_GAME_DIR:-$PORT_DIR/../game}"
export BB_DATA_DIR="${BB_DATA_DIR:-$PORT_DIR/data}"
export BB_CONFIG="${BB_CONFIG:-$BB_DATA_DIR/bbport.ini}"
export BB_USER_DIR="${BB_USER_DIR:-$PORT_DIR/../bbport-windows/saves}"
export BB_GPU_BUILD_DIR="${BB_GPU_BUILD_DIR:-out/gpu-debian13}"
export BB_LTO="${BB_LTO:-OFF}"
export BB_PGO="${BB_PGO:-off}"
export BB_BUILD_JOBS="${BB_BUILD_JOBS:-2}"

mkdir -p "$BB_DATA_DIR"
cd "$PORT_DIR"
exec bash run.sh "$@"
