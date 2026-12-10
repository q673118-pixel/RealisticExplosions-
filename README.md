# RealisticExplosions

A client-side visual-effects project for **Minecraft Java 26.3 on Starling 0.9.1**.

The project is being developed as a Sunrise content mod first. The initial scope is limited to game visuals and audio presentation:
- custom particle and smoke textures;
- animated visual assets;
- client-side sound assets;
- performance-aware visual quality settings in a later native-code stage.

This project does **not** change gameplay damage, blast calculations, block destruction, or real-world physical processes. Any large plume-like effect is a stylized in-game visual.

## Current structure

```
sunrise-mod.toml
assets/
  realistic_explosions/
.github/
  workflows/
    validate.yml
```

## Build and validate

The project uses the official Sunrise mod tool:

```sh
cargo sunrise-mod check
cargo sunrise-mod build
```

A successful content build produces:

```
target/sunrise-mod/realistic_explosions.smod
```

GitHub Actions runs the package validation on pushes and pull requests.

## Compatibility

- Minecraft Java: 26.3
- Target launcher: Starling 0.9.1
- Mod format: Sunrise `.smod`
- Initial package kind: content-only (no native Rust code yet)

The native SDK pin is intentionally not fabricated. Native code will be added only after the exact Starling-compatible Sunrise build and API surface are verified.

## Status

This is the project baseline, not a finished visual mod. Texture and sound assets still need to be integrated and validated against the 26.3 resource layout.
