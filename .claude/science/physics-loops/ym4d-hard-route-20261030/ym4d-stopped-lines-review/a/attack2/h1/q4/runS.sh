#!/bin/zsh
cd "$(dirname "$0")"
nice ./slice 0 0.85 100000 50 300 >> slice.out
nice ./slice 0 0.0337536220 100000 50 301 >> slice.out
nice ./slice 0 0.1728334942 100000 50 302 >> slice.out
nice ./slice 0 0.4032974516 100000 50 303 >> slice.out
nice ./slice 0 0.6940805539 100000 50 304 >> slice.out
nice ./slice 0 1.0059194461 100000 50 305 >> slice.out
nice ./slice 0 1.2967025484 100000 50 306 >> slice.out
nice ./slice 0 1.5271665058 100000 50 307 >> slice.out
nice ./slice 0 1.6662463780 100000 50 308 >> slice.out
nice ./slice 0 0.0287004565 100000 50 309 >> slice.out
nice ./slice 1 0.0287004565 100000 50 310 >> slice.out
nice ./slice 2 0.0287004565 100000 50 311 >> slice.out
nice ./slice 0 0.1439860108 100000 50 312 >> slice.out
nice ./slice 1 0.1439860108 100000 50 313 >> slice.out
nice ./slice 2 0.1439860108 100000 50 314 >> slice.out
nice ./slice 0 0.3235868459 100000 50 315 >> slice.out
nice ./slice 1 0.3235868459 100000 50 316 >> slice.out
nice ./slice 2 0.3235868459 100000 50 317 >> slice.out
nice ./slice 0 0.5264131541 100000 50 318 >> slice.out
nice ./slice 1 0.5264131541 100000 50 319 >> slice.out
nice ./slice 2 0.5264131541 100000 50 320 >> slice.out
nice ./slice 0 0.7060139892 100000 50 321 >> slice.out
nice ./slice 1 0.7060139892 100000 50 322 >> slice.out
nice ./slice 2 0.7060139892 100000 50 323 >> slice.out
nice ./slice 0 0.8212995435 100000 50 324 >> slice.out
nice ./slice 1 0.8212995435 100000 50 325 >> slice.out
nice ./slice 2 0.8212995435 100000 50 326 >> slice.out
nice ./slice 3 0.85 100000 50 399 >> slice.out
echo done >> slice.out
