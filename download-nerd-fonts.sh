#!/bin/sh

set -eu

: "${NERD_FONTS_VERSION:?NERD_FONTS_VERSION must be set}"

git clone --depth 1 --filter=blob:none --sparse --branch "$NERD_FONTS_VERSION" \
  https://github.com/ryanoasis/nerd-fonts.git nerd-fonts-source
git -C nerd-fonts-source sparse-checkout set src/glyphs bin/scripts/name_parser bin/scripts/braille
mkdir -p src bin/scripts
cp -R nerd-fonts-source/src/glyphs src/glyphs
cp -R nerd-fonts-source/bin/scripts/name_parser bin/scripts/name_parser
cp -R nerd-fonts-source/bin/scripts/braille bin/scripts/braille
