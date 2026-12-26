# The eclipse engine

A brass machine in your browser that predicts eclipses with gear wheels.

**[Open it](https://lanrefolarin.github.io/eclipse-engine/)**

- **Pick a day that matters to you.** The machine winds to it and finds the nearest eclipse.
- **Turn the crank.** Drag the red knob, or flick it and let it spin.
- **Break it.** Pull a wheel out, change its teeth, or centre one of the pins, and watch the predictions go wrong.

## How it works

Twenty-three wheels set the average speeds of the sun, the moon and the points where their paths cross. Two off-centre pins speed the hands up and slow them down. A blue plate with slanted ends decides what counts as an eclipse. If the moon is over blue as it passes the sun, the sun is eclipsed. If it's over blue exactly opposite the sun, the moon is.

## How good it is

For 2001 to 2100:

| | Real | Caught | False alarms | Typical error | Worst error |
|---|---|---|---|---|---|
| Solar | 224 | 224 | 1 | 14 minutes | 43 minutes |
| Lunar | 228 | 225 | 1 | 14 minutes | 35 minutes |

The pins and plate were tuned only on eclipses from 1600 to 2000. Some eclipses are borderline, so the perfect solar score is partly luck.

## What it doesn't do

- It says when an eclipse happens, not where on Earth you could see it.
- The starting positions of the hands come from modern astronomy.
- The coupling that would keep each gold arm turning steadily isn't drawn.

## Checking it

```
pip install astronomy-engine numpy
python3 check/eclipses.py
```

`check/gears.py` is the search that chose the teeth. The page is one file, `index.html`. It loads three.js and its fonts from the web.

## Sources

- Real eclipse dates: [Astronomy Engine](https://github.com/cosinekitty/astronomy). Its totals for this century match NASA's [solar](https://eclipse.gsfc.nasa.gov/SEcat5/SE2001-2100.html) and [lunar](https://eclipse.gsfc.nasa.gov/LEcat5/LE2001-2100.html) catalogues.
- The idea of a geared eclipse predictor is about two thousand years old: the Antikythera mechanism. This is a new design, not a copy.

Created with Claude.
