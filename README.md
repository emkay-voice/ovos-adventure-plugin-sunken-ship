# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-adventure-plugin-sunken-ship/main/icon.png' card_color='#0E4D64' width='50' height='50' style='vertical-align:bottom'/> The sunken ship

**Trapped in a wreck at the bottom of the sea – find a way out.** A voice adventure for
[ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure): seven places to explore,
a dozen things, a locked door, a dark corridor and a hatch bolted from the outside. Made for
[Emkay](https://emkay.ai), works on any OpenVoiceOS.

Built on [Underwater Adventure](https://github.com/forslund/underwater-adventure) by Åke Forslund
(forslund), one of the first games made for Mycroft – the same wreck and the same puzzles, rewritten
as data for the adventure engine, with a picture of every room and thing, music from the jam band, hints,
and in 14 languages.

## Play

Installing this adventure installs [ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure) too, which plays it.

Install it next to `ovos-skill-adventure`, and say:

```
"play the sunken ship"         "spil det sunkne skib"           (Danish)
```

Then *look*, *take the torch*, *go out*, *look at the plaque* … and *help* when you are stuck: it starts
with a small nudge and ends with the answer. The walkthrough is in `tests/walkthroughs.json` – don't
peek.

The music is bossa while you search and reggae when you get out (played by
[the jam band](https://github.com/emkay-voice/ovos-skill-jamband), if it is installed).

## Make your own

This repo is meant to be copied: `adventure.json` is the world, `locale/<lang>/adventure.json` the words,
`pictures/` the SVGs (drawn by `tools/draw.py`), and `pyproject.toml` has the entry point that lets the
adventure skill find it. The format is described in the engine's
[ADVENTURES.md](https://github.com/emkay-voice/ovos-skill-adventure/blob/main/ADVENTURES.md).

## Languages

Catalan, Danish, Dutch, English, French, Galician, German, Italian, Norwegian (bokmål), Portuguese
(Brazil and Portugal), Spanish, Swedish and Basque. Everything except English and Danish is machine
translated and only loosely read through by a native Dane – corrections are very welcome. The tests win
the game in every language.

## Category

**Entertainment**

## Tags

#game #adventure #interactive-fiction #underwater #emkay

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-adventure-plugin-sunken-ship/issues).

## License

GPL-3.0-or-later, like the game it is built on. Made by [emkay-voice](https://github.com/emkay-voice),
maintained by Andreas Lorensen.

The story, the puzzles and many of the texts come from
[Underwater Adventure](https://github.com/forslund/underwater-adventure) by Åke Forslund (GPL-3.0). The
texts are reworked and translated; the pictures and the music settings are new. The adventure engine,
[ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure), is a separate program
(Apache-2.0) that reads this adventure as data.
