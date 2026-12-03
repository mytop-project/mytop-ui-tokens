# Where droidtop and Enginehost keep their own copies of shared UI resources, and the migration order

Applies Mech's clarification on #206 (LANES.md, 2026-12-03): the shared UI library owns code **and** resources, with one
authoritative source for colours, spacing, typography, icons and other shared assets. Apps consume definitions or generated
bindings, keep no same-named local copies, and model product variants in the shared layer. Migration of ownership is
separate from changing any visual value; Mech has not chosen light-palette values.

Read on 2026-12-03 from droidtop `review/android-baseline-launcher-search` (`dfd4ed4a0`, plus this lane's pins), mytop-ui
`40309fb`, Enginehost's default branch, and `mytop-fedora45-handoff/WORKSTATION-CANDIDATE.md`. Counts come from `git grep`
and file listings, not from a build.

## Inventory

| Kind | Droidtop today | Enginehost today | Shared source today |
|---|---|---|---|
| Colour roles (dark) | `MenuTokens.Dark*` in `DesignTokens.kt` (Compose, in mytop-ui `components/`) | `values-night/colors.xml`, 30 `eh_*` colours | none; hand-copied from the #644 proposal into both. Three values already differ (see `reconcile-droidtop-enginehost-2026-12-03.md`) |
| Colour roles (light) | `MenuTokens.Light*` | `values/colors.xml` | none; two unrelated palettes. **Values stay as they are** until Mech chooses |
| Notice colours (info, caution, danger) | `notices/` (mytop-ui), derived from a palette | `eh_danger`, `eh_caution`, `eh_official` fixed hexes | `notices/` is the shared derivation; Enginehost does not use it |
| Accent choices | `OutsideGamingColors.ACCENTS` (6 accents in `runtime-common`, hex literals) and the theme engine's per-theme accent | one accent, `eh_accent`; engine hues `eh_engine_*` | none |
| Fallback palette hex literals | `GamingThemeMapping.kt:273` (`0xFFF2F3F5`, `0xFF1F5FD1`), `SystemThemeColors`, `EsDeGridLayout` (8 literals), `EsDeThemeRenderer` (4) | n/a | none |
| Spacing | `Space` (`Hair` 2, `Xs` 4, `Sm` 8, `Md` 12, `Lg` 16, `Xl` 24, `Xxxl` 48) | `eh_space_{xs,s,m,l}` 4/8/16/24 | none; names collide with different values (`m` is 16 here, 12 there) |
| Corners, touch target, focus stroke | `Corners`, `Measure.padTarget` 48, `FocusLook` | `eh_corner` 12, `eh_corner_small` 8, `eh_touch_target` 48, `eh_focus_stroke` 3 | none; values agree where both define one |
| Density (screen and card padding) | `SettingsLayout`, `NarrowPane` | `eh_screen_padding_*`, `eh_card_padding_*`, `values-land` | none |
| Typography | `TypeRole`, `DroidtopTypography` | `styles.xml`, `eh_launch_title_text` 26sp, `eh_glyph_text` 16sp | none |
| Icons | `QuickGlyphs.kt` and `CatalogGlyph.kt` (Compose vectors), Material icons | 14 vector drawables `ic_*.xml` (add, back, check, chevron, controller, folder, play, plugins, refresh, report, settings, setup, ...) | none; same concepts drawn twice |
| Component backgrounds | Compose (`selectionFrame`, chips, panels) | 11 drawable XMLs (`eh_card_bg`, `eh_btn_*`, `eh_chip_bg`, `eh_danger_bg`, `eh_sheet_bg`, ...) | none; the same card, chip and sheet looks, built twice |
| Launcher icon | `ic_launcher_{background,foreground,monochrome}.xml` (13 + 9 colour literals) | `ic_launcher_background.xml`, placeholder foreground and monochrome | product assets: stay with each product, but their colours should reference tokens |
| Keyboard fork | `input-keyboard` `colors.xml` 26 colours, `dimens` | n/a | fork-owned (HackersKeyboard); out of the token layer until the keyboard moves to `mytop-keyboard` |
| Lavender desktop accent | none in droidtop | none | `#AAA4E6` in the Fedora handoff: session icon `mytop-preview`, swaylock theme. Lilac's accent is pending approval |
| Dialog colours | `shell-default-hooks` `droidtop_dialog_text_secondary` `#FFD0D0D0` | n/a | a launcher-fork hook; should be a token |
| Pythia (HTML) | its own CSS | n/a | mytop-ui's plan is `tokens.css` generated from the same source (README, #867 step 3); not read here |

## Rules the migration follows

1. **Ownership first, values second.** Each step below moves who defines a token, with the values byte-identical to what each
   app ships now. A value change is its own commit, after, and only for what Mech decides.
2. **No same-named copies.** Where droidtop and Enginehost both ship `Dark surface variant`, the shared source has one
   definition. Today's three dark differences cannot be moved "byte-identically" for both, so the shared source carries both
   values as named product variants (documented, e.g. `surfaceVariant` and `surfaceVariant.enginehost`) until Mech picks one.
3. **One light palette (Mech, #206 follow-up).** Both apps consume the same light palette from this package; app-specific
   light palettes under shared names are not allowed. Until Mech picks values, the two current sets sit in the source as
   *candidates* (`light.candidate.droidtop`, `light.candidate.enginehost`), each app still shipping its own bytes, and the
   migration does not touch them. The coordinator's recommendation to start from Enginehost's set is not a choice made here.
   Name-by-name diff and Enginehost contrast ratios: `light-palette-diff-and-contrast-2026-12-03.md`.
4. **Generated bindings.** The source is one data file (colour roles per scheme and variant, spacing steps by value,
   corners, touch and focus sizes, type roles) in `mytop-ui-tokens`; a generator emits Compose `DesignTokens`, Android
   `colors.xml`/`dimens.xml` and `tokens.css`. The generated files are checked in and a CI diff proves they match.
5. **Names by role, spacing by step.** `m` means 16 in Enginehost and 12 in droidtop, so spacing steps are named by value
   (`space-4`, `space-8`, `space-12`, ...) in the source and each app's generated binding keeps its local names, with one
   generator test per app that its names resolve to today's dp.

## Migration order

1. **Source file and generator, no consumer.** `mytop-ui-tokens`: the data file transcribed from droidtop's `DesignTokens.kt`
   and Enginehost's XML, with a test that reads each app's current values from a checked-in snapshot and fails on any
   difference. Output not wired in yet.
2. **Droidtop colours and spacing.** Generate `MenuTokens` colours and `Space` from the source (droidtop's values; the
   Compose side already compiles from mytop-ui, so this is a change inside the pinned library).
3. **Enginehost spacing, corners, touch, focus stroke.** Generated `dimens.xml` replaces the hand-written one: values agree
   today, so this changes nothing visible. Enginehost pins the token package.
4. **Enginehost dark colours as named variants, light colours as the candidate set.** Generated `colors.xml` and
   `values-night/colors.xml`, byte-for-byte today's values.
5. **Dark reconciliation (needs Mech).** Collapse the three differing dark values to one, as a separate visible-change commit.
6. **Light palette (needs Mech).** Mech picks values (the coordinator suggests starting from Enginehost's contrast-checked
   set); the picked palette replaces both candidates, droidtop and Enginehost both consume it, and the generator's contrast
   test (text 4.5:1, large text and UI 3:1) gates it. Representative screens in both apps are checked before it merges.
   Separate visible-change commit; droidtop gains roles it has no value for today (containers, danger, good).
7. **Fallback and accent literals.** Move `OutsideGamingColors.ACCENTS`, `GamingThemeMapping` fallbacks, `shell-default-hooks`
   dialog colour and the launcher-icon colours onto tokens. Add the Lavender accent `#AAA4E6` as a token here, for the
   Plasma side (session icon, lock theme) to consume; Lilac's stays unset until approved.
8. **Icons.** One icon set in the shared layer (vector source, rendered to Compose `ImageVector` and Android vector
   drawables); first the 14 Enginehost glyphs that have a droidtop twin.
9. **Component backgrounds.** Enginehost's 11 drawable XMLs become generated from the same component specs the Compose
   components use; last, because it touches layouts.
10. **Typography roles** alongside step 8.

Steps 1 to 4 and 7 move ownership with no value change and can proceed without a decision; 5 and 6 wait for Mech.
