
# PlusCosmeticUnlocker

A client-side addon for [PolyPlus](https://github.com/Polyfrost/PolyPlus) that makes cosmetics and emotes available locally. Other players do not see unlocked items, and unlocked items are not sent to the PolyPlus server.

<img width="360" height="324" alt="wardrobe" src="https://github.com/user-attachments/assets/dc52e38f-fc5e-494b-8b0e-a0cb89167559" />

Unlocked cosmetics can be equipped in the wardrobe and persist between sessions. Emotes play locally from the emote wheel. Your choices are stored in `config/cosmeticsunlocker-equipped.properties`.

## Installation

Download the jar matching your Minecraft version from [Releases](https://github.com/liwwyy/PlusCosmeticsUnlocker/releases), and install it alongside PolyPlus, OneConfig and the appropriate loader: Ornithe for 1.8.9, or Fabric for the modern versions. PolyPlus must be installed; no specific PolyPlus version is required by this mod. Compatibility patches may be needed when PolyPlus changes.

Build targets: 1.8.9; 1.21.1, 1.21.4, 1.21.5, 1.21.8, 1.21.10, 1.21.11; 26.1, 26.1.1, 26.1.2, 26.2, 26.3, 26.4, and 26.4.1. These targets have been compiled; in-game compatibility has not been verified for all versions. Java 25 is required by the current builds.

## Building and releases

See [BUILDING.md](BUILDING.md) for build instructions. GitHub Actions builds each target on pushes to `main`; pushing a tag beginning with `v` builds every target and publishes the jars as a GitHub release after all builds succeed. Set `mod_version` in `gradle.properties` before tagging a release.

This project is not affiliated with or endorsed by Polyfrost.

## Credits

Based on the [original Cosmetics Unlocker project by Directives](https://github.com/DirectivesMods/CosmeticsUnlocker). Licensed under the [MIT License](LICENSE).
