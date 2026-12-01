#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl --fail --location --retry 2 --connect-timeout 30 https://ffmpeg.org/releases/ffmpeg-4.4.2.tar.xz -o "$tmp/ffmpeg.tar.xz"
echo "af419a7f88adbc56c758ab19b4c708afbcae15ef09606b82b855291f6a6faa93  $tmp/ffmpeg.tar.xz" | sha256sum --check --strict
tar -xJf "$tmp/ffmpeg.tar.xz" -C "$tmp"
cd "$tmp/ffmpeg-4.4.2"
./configure --prefix=/usr/local --disable-doc --disable-debug --disable-autodetect \
    --enable-gpl --enable-libx264 --enable-libfreetype --enable-zlib \
    --enable-pthreads --enable-static --disable-shared
make -j"${CLAY_BUILD_JOBS:-4}"
make install
ffmpeg -version | head -1 | grep -E '^ffmpeg version 4\.4\.2 '
ffprobe -version | head -1 | grep -E '^ffprobe version 4\.4\.2 '
