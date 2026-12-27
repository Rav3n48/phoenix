# Phoenix

A graphical desktop application for managing tables in Gamenet environments.

## Overview

Phoenix is a Python-based GUI tool designed to simplify table management tasks through a clean interface and configurable system.  
It supports themes, multiple languages, and flexible configuration handling to adapt to different setups.

## Features

- A user-friendly graphical interface
- Centralized configuration management
- Theme customization
- Multi-language support (Qt Linguist)

## Running

```bash
pip install -r requirements.txt
python main.py
```

## Project layout

```
main.py                  Entry point
phoenix/
├── app.py               Application bootstrap (translator, theme, window)
├── config.json          Settings (written by the app)
├── locale/              Translation files (see below)
├── core/                Paths, config, i18n, theming, pricing logic
├── ui/                  Main window and dialogs
└── resources/           Stylesheet, icons and theme definitions
```

## Translations

All user-visible strings use Qt's translation system (`tr()` in the
code). Translation sources live in `phoenix/locale/` as
`phoenix_<code>.ts` (e.g. `phoenix_en.ts`, `phoenix_fa.ts`), compiled
to `.qm` files that the app loads at startup:

```bash
pylupdate5 phoenix/**/*.py -ts phoenix/locale/phoenix_fa.ts
lrelease phoenix/locale/phoenix_fa.ts
```

The active language is the `LANGUAGE` setting in `phoenix/config.json`
(`en`, `fa`, ...); legacy values `english`/`farsi` are migrated
automatically. Changing the language in Settings takes effect on the
next start. If no `.qm` file exists for the selected language, the
English source strings are shown.

## Screenshots

![Phoenix Screenshot](images/screenshots/Screenshot1.png)
![Phoenix Screenshot](images/screenshots/Screenshot2.png)
![Phoenix Screenshot](images/screenshots/Screenshot3.png)
![Phoenix Screenshot](images/screenshots/Screenshot4.png)