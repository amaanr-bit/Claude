# Epstein files shred index

A web page that lists every source of shredded paper found in the released Epstein files, sets the FBI Lab's 2021 rebuild beside JShred's, links rebuilt pages to unshredded copies, and shows the photos of the 2005 Palm Beach shreds and the Little St. James shredder.

- `index.html`: the page. Open it in a browser.
- `data.js`: 171 JShred panels (titles and strip counts from https://jmail.world/jshred) and labels for the 72 FBI Lab pages.
- `img/`: small images made from the public PDFs. `itinerary-jshred.jpg` is by Thijs Simonian (JShred).
- `build_images.sh`: remakes the other images. The PDFs are at `https://media-cdn.rollcall.com/epstein-files/<EFTA number>.pdf`.
