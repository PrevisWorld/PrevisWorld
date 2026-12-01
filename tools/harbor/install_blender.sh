#!/bin/bash
set -euo pipefail
archive=blender-4.5.3-linux-x64.tar.xz
digest=975c58fcb244273838534bba771e64ad87739216b0f9b39a888531a49a72d845
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for origin in https://download.blender.org/release/Blender4.5 https://mirrors.ocf.berkeley.edu/blender/release/Blender4.5; do
    if curl --fail --location --retry 2 --connect-timeout 30 "$origin/$archive" -o "$tmp/$archive"; then
        break
    fi
done
echo "$digest  $tmp/$archive" | sha256sum --check --strict
mkdir -p /opt/blender
tar -xJf "$tmp/$archive" --strip-components=1 -C /opt/blender
/opt/blender/blender --version | head -1 | grep -Fx 'Blender 4.5.3 LTS'
