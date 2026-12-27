# Striddent: The Long Water

A walking game for one phone. Real streets and parks, an invented Order, and a sextant that opens to 60 degrees at 3 miles a day.

- **Play it:** https://ghostarchitecture.github.io/long-water/
- **Privacy:** https://ghostarchitecture.github.io/long-water/privacy.html

## What is here

| Path | What it is |
|---|---|
| `index.html` | The whole game, in one file. The web version and the iPhone app both run it |
| `atlas.json` | The Grounds: parks, closed trail loops ("Rounds") and the links between them |
| `ios-app/` | The iPhone app: a Capacitor shell, a Swift layer (save, Apple Health, Apple Maps routes) and a Home Screen widget |
| `cornucopia/` | Sonic Cornucopia: a separate music visualizer, equalizer and song blender in Striddent's style. `ear.js` listens to songs on the device. It reads only the look from a Striddent save and writes nothing to it |
| `tools/atlas/` | The scripts that built `atlas.json` |
| `tools/tests/` | Browser tests, as they were run during development. They hold paths of the machine they ran on |
| `.github/workflows/ios.yml` | Compiles the app on a Mac and runs it in the simulator |

## What is real and what is not

The seals, parks and trails stand at real places. Each "On record" note links its source. The Order, the courts, the wardens and every story are invented.
Battlefields, memorials, Indigenous sites and other solemn ground carry no invented story and no bonus.

## Credits and licenses

- Map data and trail shapes © OpenStreetMap contributors. `atlas.json` holds data derived from OpenStreetMap and is offered under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
- National sites, their descriptions and loop hikes come from the National Park Service API. The Park Service has no part in this project and does not endorse it.
- Map drawing by MapLibre GL JS (BSD 3-Clause). Map squares by OpenFreeMap.
- Lettering: Fraunces, Faustina, Grenze Gotisch, Alegreya and Alegreya Sans, under the SIL Open Font License.
- Trail lengths are measured from the mapped line. They can differ from a park's own figure, and a mapped trail can be closed. Check with the park before you go.

## Not verified yet

The iPhone app compiles and opens in Apple's simulator. It has not run on an iPhone. iCloud, Apple Health, the compass and the camera are untested there.
