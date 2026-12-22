#!/bin/sh
# Makes the page's images from the public PDFs. Needs poppler-utils and ImageMagick.
# usage: build_images.sh <folder with the PDFs> <output folder>
set -e
P=$1; O=$2; T=$(mktemp -d)
pdftoppm -r 60 -png "$P/EFTA00259587.pdf" "$T/b"
pdftoppm -r 60 -f 5 -l 76 -png "$P/EFTA00276784.pdf" "$T/l"
for f in "$T"/b-*.png; do n=$(basename "$f" .png | cut -d- -f2 | sed 's/^0*//'); convert "$f" -resize 240x -quality 72 "$O/board-$n.jpg"; done
# Page 46 of the lab record is left out: the DOJ redacted most of that picture.
for f in "$T"/l-*.png; do n=$(basename "$f" .png | cut -d- -f2 | sed 's/^0*//'); [ "$n" = 46 ] || convert "$f" -gravity north -crop 100%x88%+0+0 +repage -resize 220x -quality 72 "$O/lab-$n.jpg"; done
# Staff directories: soften so that names and phone numbers cannot be read.
for n in 5 25 29 31 36 54; do convert "$O/lab-$n.jpg" -blur 0x1.6 -quality 72 "$O/lab-$n.jpg"; done
pdftoppm -r 200 -singlefile -png "$P/EFTA00173098.pdf" "$T/bag"
convert "$T/bag.png" -crop 2560x3000+260+320 +repage -resize 1400x -quality 80 "$O/bag.jpg"
pdftoppm -r 110 -f 33 -l 33 -singlefile -png "$P/EFTA00276784.pdf" "$T/fbi"
convert "$T/fbi.png" -gravity north -crop 88%x86%+0+0 +repage -resize 900x -quality 80 "$O/itinerary-fbi.jpg"
pdftoppm -r 110 -f 2 -l 2 -singlefile -png "$P/EFTA00304214.pdf" "$T/int"
convert "$T/int.png" -resize 900x -quality 80 "$O/itinerary-intact.jpg"
pdfimages -png "$P/EFTA00244426.pdf" "$T/pb05"
convert "$T/pb05-000.png" -crop 700x560+90+50 +repage -quality 84 "$O/palmbeach-2005.jpg"
pdftoppm -r 96 -singlefile -png "$P/EFTA00173089.pdf" "$T/pbfbi"
convert "$T/pbfbi.png" -crop 950x1080+800+30 +repage -quality 82 "$O/palmbeach-fbi.jpg"
pdftoppm -r 150 -singlefile -png "$P/EFTA00002093.pdf" "$T/shr"
convert "$T/shr.png" -crop 744x920+260+552 +repage -resize 900x -quality 82 "$O/shredder.jpg"
# Pack the thumbnails into two sheets, 10 across, 240x300 each.
C="-background #dfe3d6 -gravity north -extent 240x300"
for n in $(seq 1 109); do convert "$O/board-$n.jpg" -resize 240x300 $C "$T/s-board-$(printf %03d $n).png"; done
for n in $(seq 5 76); do if [ "$n" = 46 ]; then convert -size 240x300 xc:#23272b "$T/s-lab-046.png"; else convert "$O/lab-$n.jpg" -resize 240x300 $C "$T/s-lab-$(printf %03d $n).png"; fi; done
montage "$T"/s-board-*.png -tile 10x -geometry +0+0 -quality 72 "$O/boards.jpg"
montage "$T"/s-lab-*.png -tile 10x -geometry +0+0 -quality 72 "$O/lab.jpg"
rm "$O"/board-*.jpg "$O"/lab-*.jpg
rm -r "$T"
