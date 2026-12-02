# IPTV players by platform (open data, CC0)

Which platforms eight IPTV players run on: Windows, Mac, Android TV / Google TV, Fire TV, Android phone / tablet, iPhone / iPad, Apple TV, Samsung TV (Tizen) and LG TV (webOS).

The same table is shown, with links, at https://nightmaretv.net/compare

| File | Contents |
|---|---|
| `iptv-player-platforms.json` | Full data: players, platforms, status, note, source URL, check date |
| `iptv-player-platforms.csv` | One row per player and platform |
| `verify.py` | Checks the file's structure; with `--links`, also checks that every source URL still answers |

## How to read a cell

- **yes**: the developer offers an official build for that platform today.
- **no**: the developer's own pages show it is not offered, or the app is built for one platform only.
- **unverified**: no clear evidence either way. We do not guess.
- **in testing**: not released yet.

Unofficial ports, emulators and look-alike apps with similar names do not count. Every `yes` and `no` cell names the page it is based on. Last checked: 2026-12-02.

## Who maintains this

Nightmare TV, which makes one of the listed players. We tried to be fair to every player, including our own: our row shows the platforms we do not support. If a cell is wrong, please open an issue or write to support@nightmaretv.net.

## License

Dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Use it for anything, no attribution required. Product names are trademarks of their owners.
