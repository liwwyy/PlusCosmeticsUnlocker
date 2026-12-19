# Building

The Gradle wrapper uses Java 25. Choose a Minecraft version with `-Pminecraft_version`, for example:

```sh
./gradlew build -Pminecraft_version=1.21.1
```

The output is in `build/libs`. The build selects a PolyPlus artifact for compilation, but the mod metadata accepts any installed PolyPlus version. Compatibility with future PolyPlus versions is not guaranteed.

If the JetBrains Skiko repository is unavailable, `-PskipSkiko=true` excludes Skiko from dependency resolution to allow a build. This is a build-only workaround: running the development client requires its normal runtime dependencies.

Configured build targets are 1.8.9, 1.21.1, 1.21.4, 1.21.5, 1.21.8, 1.21.10, 1.21.11, 26.1, 26.1.1, 26.1.2, 26.2, 26.3, 26.4, and 26.4.1. A successful build does not verify mixin compatibility or in-game behavior.
