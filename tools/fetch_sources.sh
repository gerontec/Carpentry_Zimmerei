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
get practicalmethods00ogdeuoft ogden1912 .pdf _djvu.txt _abbyy.gz
get ST_31-91B_Special_Forces_Medical_Handbook st31-91b .pdf _djvu.txt _abbyy.gz
get HandbookOfTheHospitalCorpsUSN1939 hospcorps1939 .pdf
get FM8-40 fm8-40 .pdf _djvu.txt _abbyy.gz
getf() {  # getf <archive id> <local dir> <remote file name> <local file name>
    mkdir -p "sources/$2"
    enc=$(python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1]))' "$3")
    [ -s "sources/$2/$4" ] || curl -sL --fail -o "sources/$2/$4" "https://archive.org/download/$1/$enc"
}
R="Rigging Techniques, Procedures, And Applications (FM 5-125)(2001)"
getf RiggingTechniquesProceduresAndApplicationsFM51252001 fm5-125 "$R.pdf" fm5-125.pdf
getf RiggingTechniquesProceduresAndApplicationsFM51252001 fm5-125 "${R}_djvu.txt" fm5-125_djvu.txt
getf RiggingTechniquesProceduresAndApplicationsFM51252001 fm5-125 "${R}_abbyy.gz" fm5-125_abbyy.gz
getf RiggingTechniquesProceduresAndApplicationsFM51252001 fm5-125 "${R}_scandata.xml" fm5-125_scandata.xml
for suf in .pdf _djvu.txt _abbyy.gz; do getf CAT87202664 privy1911 farmbul0463$suf farmbul0463$suf; done
# page images at the resolution of the OCR coordinates
(cd sources/tm5-460 && unzip -q -o armytechnicalman003487mbp_tif.zip)
render() { mkdir -p "sources/$1/pages"; [ -n "$(ls "sources/$1/pages")" ] || pdftoppm -r "$3" -gray -png "sources/$1/$2.pdf" "sources/$1/pages/p"; }
render winter1943 GermanWinterWarfare1943 300
render TM5-296 TM5-296 600
render TM5-297 TM5-297 600
render GermanMethodsOfWarfareInTheLibyanDesert GermanMethodsOfWarfareInTheLibyanDesert 200
render ropeways1911 aerialorwirerope00wallrich 300
render fm5-125 fm5-125 300
render ogden1912 practicalmethods00ogdeuoft 300
# ST 31-91B: two book pages per scan -> single pages h-NNN.png (index map: ABBYY page-number positions)
render st31-91b ST_31-91B_Special_Forces_Medical_Handbook 100
[ -n "$(ls sources/st31-91b/pages/h-* 2>/dev/null)" ] || python3 tools/split_spreads.py sources/st31-91b/pages
# Hospital Corps 1939: one book page per scan, p-NNNN.png (text: Mayan OCR, doc 425)
render hospcorps1939 HandbookOfTheHospitalCorpsUSN1939 100
