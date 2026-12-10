# RealisticExplosions

Client-side visual resource mod for **Minecraft Java 26.3 on Starling 0.9.1**.

## Included in 0.2.0

- Replaces the vanilla `minecraft:explosion` particle sprite set with a 12-frame animation.
- Replaces the vanilla `minecraft:smoke` particle sprite set with an 8-frame drifting smoke animation.
- Generates 64×64 RGBA PNG sprites deterministically from the checked-in Python generator.
- Keeps vanilla particle providers, timing, spawn behavior, and normal particle-setting/distance limits. No gameplay damage, blast calculations, or block interaction is changed.

The smoke override is global: it also affects other vanilla effects that use `minecraft:smoke`, not only TNT.

## Compatibility

- Minecraft Java: 26.3
- Target launcher: Starling 0.9.1
- Package: Sunrise `.smod`, content-only
- Native Rust and sound-event interception are not included yet. The exact Sunrise SDK commit embedded in Starling 0.9.1 has not been verified, so no speculative SDK pin is used.

## Build locally

Install Python 3, Rust and the pinned official Sunrise mod tool:

```sh
python3 tools/generate_particles.py
cargo install --locked --git https://github.com/sunrise-org/sunrise --rev 074eb1d37aa7eb844faea57a2f95d7675dae6e24 cargo-sunrise-mod
cargo sunrise-mod check
cargo sunrise-mod build
```

Output: `target/sunrise-mod/realistic_explosions.smod`.

## Install and test in Starling

1. Download the `realistic_explosions.smod` artifact from GitHub Actions.
2. Import it into Starling and enable **Realistic Explosions** in Mods.
3. Restart/reload the game.
4. Test one TNT, then a small group of TNTs.
5. Check frame animation, smoke fade, and responsiveness with Particles set to Decreased or Minimal.

Actions validates, packages and checks the archive. Only an in-game test can confirm rendering in Starling 0.9.1 on the target device.

## Scope

Client-side visual presentation only. No changes to gameplay damage, blast calculations, or block destruction.
