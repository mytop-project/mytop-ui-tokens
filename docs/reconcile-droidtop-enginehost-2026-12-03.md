# Droidtop and Enginehost design tokens: the reconcile table (tracker #206, step one)

Step one of #206 is to write the two tables side by side and name the differences; no value is changed here, and the owner
decides any change. The issue text (written 2026-10) is out of date: both apps have moved since. Sources read on 2026-12-03:

- Droidtop (Compose): mytop-ui `components/.../shell/gamepad/DesignTokens.kt` at `40309fb` (`Space`, `Measure`, `Corners`,
  `MenuTokens` colours at lines 417-476).
- Enginehost (XML): `app/src/main/res/values/{colors,dimens}.xml` and `values-night/colors.xml` on mytop-project/enginehost
  default branch. Its header says the palette was taken from the droidtop proposal (tracker #644, section 4) and that the
  light set was derived by the proposal's contrast guard (4.5:1 on the ground).

## Dark palette (the one the proposal specifies)

| Role | Droidtop `Dark*` | Enginehost `eh_*` (night) | Same |
|---|---|---|---|
| background | `#11151C` | `#11151C` (`eh_background`) | yes |
| on background / text | `#F2F5F9` | `#F2F5F9` (`eh_text_primary`) | yes |
| surface | `#181D26` | `#181D26` | yes |
| surface variant | `#262D3A` | `#222936` | **no** |
| on surface variant / secondary text | `#A9B4C4` | `#A9B4C4` (`eh_text_secondary`) | yes |
| accent / primary | `#3BB5FF` | `#3BB5FF` | yes |
| on accent | `#0B1220` | `#06121C` | **no** (both near-black) |
| tertiary / caution | `#F5B33D` | `#F5B33D` (`eh_caution`) | yes |
| outline | `#3A4352` | `#393E49` | **no** |
| sheet | `#1E2430` | `#1E2430` | yes |
| menu | `#262D3A` | `#262D3A` | yes |

Enginehost's `eh_surface_variant` `#222936` is a different value from droidtop's surface variant `#262D3A`, and equals neither;
droidtop's menu (`#262D3A`) is the value Enginehost calls menu. Droidtop also has `DarkSurfaceLow` `#141920` and
`DarkOnTertiary` `#11151C`, which Enginehost has no role for.

## Light palette (not from the proposal; each app derived its own)

| Role | Droidtop `Light*` | Enginehost (day) |
|---|---|---|
| background | `#F5F5F3` (warm grey) | `#EEF1F6` (blue-grey) |
| text | `#1C1C1E` | `#121821` |
| surface | `#FFFFFF` | `#FFFFFF` |
| surface variant | `#E9E9E6` | `#E4E8EF` |
| secondary text | `#45454A` | `#4B5768` |
| accent / primary | `#2F5DC8` (blue) | `#0072B8` (azure, `#3BB5FF` darkened to pass 4.5:1) |
| on accent | `#FFFFFF` | `#FFFFFF` |
| tertiary / caution | `#7A5400` | `#966308` |
| outline | `#C9C9C5` | `#D3D9E2` |

The light sets differ in hue family and in the accent. The 2026-10 issue named `#2F5DC8` vs `#2F62D8`; Enginehost's accent has
since been replaced by the proposal's azure. **Decision for the owner:** keep two light palettes, or make Enginehost's the
reference (it states how it was derived), or derive both from the dark azure by the contrast guard.

## Spacing and shape

| Token | Droidtop | Enginehost |
|---|---|---|
| hairline | `Hair` 2dp | none |
| xs | `Xs` 4dp | `eh_space_xs` 4dp |
| s | `Sm` 8dp | `eh_space_s` 8dp |
| m | `Md` 12dp | `eh_space_m` **16dp** |
| l | `Lg` 16dp | `eh_space_l` **24dp** |
| xl | `Xl` 24dp | none |
| xxxl | `Xxxl` 48dp | none |
| corner | `Panel`/`Tile` 12dp, `Crisp` 8dp | `eh_corner` 12dp, `eh_corner_small` 8dp |
| touch / pad target | `Measure.padTarget` 48dp | `eh_touch_target` 48dp |
| focus stroke | see `FocusLook` (MotionTokens) | `eh_focus_stroke` 3dp |

The names collide with different values: Enginehost's `m` and `l` are droidtop's `Lg` and `Xl`. A shared source must key
steps by value or name them by role; a generator that maps by name would silently change one app's spacing.

## What a generator would need

1. A choice on the light palette (owner).
2. A role vocabulary both can map to: ground, surface, surface-variant, sheet, menu, outline, text, text-secondary, accent,
   on-accent, caution, danger, good. Danger and good already exist in Enginehost (`eh_danger`, `eh_official`); droidtop draws
   them from `NoticeColors` (mytop-ui `notices/`), derived rather than fixed, so the two are not directly comparable.
3. Spacing keyed by value.
4. Engine family hues (`eh_engine_*`) stay Enginehost's own.

Nothing here has been run; the values were read from the files named above.
