#!/bin/sh
# Download the public-domain source works from the Internet Archive into sources/<id>/
# and render page images for tools/extract_figures.py.
set -e
cd "$(dirname "$0")/.."
get() {  # get <archive id> <local dir> <file suffix>...
    id=$1; dir=$2; shift 2
    mkdir -p "sources/$dir"
    for suf in "$@"; do
        [ -s "sources/$dir/$id$suf" ] || curl -sL --fail -o "sources/$dir/$id$suf" "https://archive.org/download/$id/$id$suf"
    done
}
get armytechnicalman003487mbp tm5-460 .pdf _djvu.txt _abbyy.gz _tif.zip
get GermanWinterWarfare1943 winter1943 .pdf _djvu.txt _abbyy.gz
get TM5-296 TM5-296 .pdf _djvu.txt _abbyy.gz
get TM5-297 TM5-297 .pdf _djvu.txt _abbyy.gz
get GermanMethodsOfWarfareInTheLibyanDesert GermanMethodsOfWarfareInTheLibyanDesert .pdf _djvu.txt _abbyy.gz
get aerialorwirerope00wallrich ropeways1911 .pdf _djvu.txt _abbyy.gz
# page images at the resolution of the OCR coordinates
(cd sources/tm5-460 && unzip -q -o armytechnicalman003487mbp_tif.zip)
render() { mkdir -p "sources/$1/pages"; [ -n "$(ls "sources/$1/pages")" ] || pdftoppm -r "$3" -gray -png "sources/$1/$2.pdf" "sources/$1/pages/p"; }
render winter1943 GermanWinterWarfare1943 300
render TM5-296 TM5-296 600
render TM5-297 TM5-297 600
render GermanMethodsOfWarfareInTheLibyanDesert GermanMethodsOfWarfareInTheLibyanDesert 200
render ropeways1911 aerialorwirerope00wallrich 300
