# Light palettes: name-by-name diff and contrast data (tracker #206)

Data only. **No light value is chosen or changed here**; Mech picks. Mech's clarification: Droidtop and Enginehost consume
the same light palette from this package. The coordinator recommends (not approval) starting from Enginehost's contrast-checked
set. Sources: droidtop `MenuTokens.Light*` (mytop-ui `DesignTokens.kt:434-444` at `40309fb`) and Enginehost
`app/src/main/res/values/colors.xml`, read 2026-12-03. Ratios are WCAG 2.x relative luminance, computed with a script
(not a screenshot or a device), sRGB, no alpha.

## Diff by role

| Role | Droidtop light | Enginehost light (`eh_*`) | Relation |
|---|---|---|---|
| background | `#F5F5F3` | `#EEF1F6` | differ (warm grey vs blue-grey) |
| surface | `#FFFFFF` | `#FFFFFF` | same |
| surface variant | `#E9E9E6` | `#E4E8EF` | differ |
| sheet / menu surface | no light role (dark has `DarkSheet`, `DarkMenu`) | `#FFFFFF`, `#FFFFFF` | Enginehost only |
| outline | `#C9C9C5` | `#D3D9E2` | differ |
| text primary (on background, on surface) | `#1C1C1E` | `#121821` | differ |
| text secondary (on surface variant) | `#45454A` | `#4B5768` | differ |
| accent / primary | `#2F5DC8` | `#0072B8` | differ (blue vs azure) |
| accent, pressed | none | `#005D97` | Enginehost only |
| on accent | `#FFFFFF` | `#FFFFFF` | same |
| accent container, pressed, on container | none | `#E0EEF6`, `#CCE3F1`, `#001C2E` | Enginehost only |
| tertiary / caution | `#7A5400` | `#966308` | differ |
| on tertiary | `#FFFFFF` | none (`eh_on_caution_container` `#261902` is on its container) | differ in shape |
| caution container | none | `#F2ECE1` | Enginehost only |
| danger, danger container, on container | none (droidtop derives them in `notices/`) | `#DC0007`, `#FBE0E1`, `#370002` | Enginehost only |
| good ("official") + container + on | none (derived in `notices/`) | `#1F7D4A`, `#E4EFE9`, `#081F12` | Enginehost only |
| community + container + on | none | `#4C555F`, `#E6E9ED`, `#2E353D` | Enginehost only |
| focus ring / fill | `FocusLook` (separate) | `eh_focus_ring` = accent, `eh_focus_fill` = accent container | aliases in Enginehost |
| engine hues (`eh_engine_*`) | n/a | seven fixed hues | product-specific, stay Enginehost's |

Of 13 roles both apps name, 2 are equal (surface, on accent) and 9 differ; droidtop has no value at all for 17 Enginehost
roles. Droidtop's notice colours are derived at runtime from the palette (`notices/`), not stored, so adopting a stored
Enginehost set means deciding whether `notices/` keeps deriving or reads the stored values.

## Contrast: Enginehost light palette

Thresholds: normal text 4.5:1, large text (18pt, or 14pt bold) 3:1, UI components and graphical objects 3:1 (WCAG 2.1 SC 1.4.3,
1.4.11). "AAA" = 7:1 for text.

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| text_primary `#121821` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 15.74 | AAA |
| text_primary `#121821` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 17.82 | AAA |
| text_primary `#121821` | surface_variant `#E4E8EF` | text (4.5:1; 3:1 large) | 14.50 | AAA |
| text_secondary `#4B5768` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 6.48 | AA |
| text_secondary `#4B5768` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 7.34 | AAA |
| text_secondary `#4B5768` | surface_variant `#E4E8EF` | text (4.5:1; 3:1 large) | 5.97 | AA |
| on_accent `#FFFFFF` | accent `#0072B8` | text (4.5:1; 3:1 large) | 5.12 | AA |
| on_accent `#FFFFFF` | accent_pressed `#005D97` | text (4.5:1; 3:1 large) | 6.97 | AA |
| accent `#0072B8` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 4.53 | AA |
| accent `#0072B8` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 5.12 | AA |
| on_accent_container `#001C2E` | accent_container `#E0EEF6` | text (4.5:1; 3:1 large) | 14.71 | AAA |
| on_accent_container `#001C2E` | accent_container_pressed `#CCE3F1` | text (4.5:1; 3:1 large) | 13.13 | AAA |
| danger `#DC0007` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 4.58 | AA |
| danger `#DC0007` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 5.19 | AA |
| on_danger_container `#370002` | danger_container `#FBE0E1` | text (4.5:1; 3:1 large) | 14.49 | AAA |
| official `#1F7D4A` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 4.53 | AA |
| official `#1F7D4A` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 5.13 | AA |
| on_official_container `#081F12` | official_container `#E4EFE9` | text (4.5:1; 3:1 large) | 14.67 | AAA |
| caution `#966308` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 4.54 | AA |
| caution `#966308` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 5.14 | AA |
| on_caution_container `#261902` | caution_container `#F2ECE1` | text (4.5:1; 3:1 large) | 14.61 | AAA |
| community `#4C555F` | background `#EEF1F6` | text (4.5:1; 3:1 large) | 6.69 | AA |
| community `#4C555F` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 7.58 | AAA |
| on_community_container `#2E353D` | community_container `#E6E9ED` | text (4.5:1; 3:1 large) | 10.19 | AAA |
| outline `#D3D9E2` | background `#EEF1F6` | UI component or graphic (3:1) | 1.25 | fail |
| outline `#D3D9E2` | surface `#FFFFFF` | UI component or graphic (3:1) | 1.42 | fail |
| accent `#0072B8` | background `#EEF1F6` | UI component or graphic (3:1) | 4.53 | pass |
| accent `#0072B8` | surface `#FFFFFF` | UI component or graphic (3:1) | 5.12 | pass |
| accent `#0072B8` | accent_container `#E0EEF6` | UI component or graphic (3:1) | 4.33 | pass |
| danger `#DC0007` | surface `#FFFFFF` | UI component or graphic (3:1) | 5.19 | pass |
| official `#1F7D4A` | surface `#FFFFFF` | UI component or graphic (3:1) | 5.13 | pass |
| caution `#966308` | surface `#FFFFFF` | UI component or graphic (3:1) | 5.14 | pass |

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| text_primary `#1C1C1E` | background `#F5F5F3` | text (4.5:1; 3:1 large) | 15.59 | AAA |
| text_primary `#1C1C1E` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 17.01 | AAA |
| text_primary `#1C1C1E` | surface_variant `#E9E9E6` | text (4.5:1; 3:1 large) | 13.99 | AAA |

`outline` is the divider and card edge. WCAG 1.4.11 does not require 3:1 for a purely decorative divider, but it does for the
only visible boundary of an input; the checks above show the outline would fail as an input's sole boundary on both
palettes. Whether any screen relies on it that way is not checked here (needs the representative-screens pass).

## Contrast: Droidtop light palette (for comparison, same method)

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| text_primary `#1C1C1E` | background `#F5F5F3` | text (4.5:1; 3:1 large) | 15.59 | AAA |
| text_primary `#1C1C1E` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 17.01 | AAA |
| text_primary `#1C1C1E` | surface_variant `#E9E9E6` | text (4.5:1; 3:1 large) | 13.99 | AAA |
| text_secondary `#45454A` | background `#F5F5F3` | text (4.5:1; 3:1 large) | 8.73 | AAA |
| text_secondary `#45454A` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 9.53 | AAA |
| text_secondary `#45454A` | surface_variant `#E9E9E6` | text (4.5:1; 3:1 large) | 7.84 | AAA |
| on_accent `#FFFFFF` | accent `#2F5DC8` | text (4.5:1; 3:1 large) | 5.96 | AA |
| accent `#2F5DC8` | background `#F5F5F3` | text (4.5:1; 3:1 large) | 5.46 | AA |
| accent `#2F5DC8` | surface `#FFFFFF` | text (4.5:1; 3:1 large) | 5.96 | AA |
| caution `#7A5400` | background `#F5F5F3` | text (4.5:1; 3:1 large) | 6.21 | AA |
| on_caution `#FFFFFF` | caution `#7A5400` | text (4.5:1; 3:1 large) | 6.78 | AA |
| outline `#C9C9C5` | background `#F5F5F3` | UI component or graphic (3:1) | 1.52 | fail |
| outline `#C9C9C5` | surface `#FFFFFF` | UI component or graphic (3:1) | 1.66 | fail |
| accent `#2F5DC8` | background `#F5F5F3` | UI component or graphic (3:1) | 5.46 | pass |
| accent `#2F5DC8` | surface `#FFFFFF` | UI component or graphic (3:1) | 5.96 | pass |

Droidtop has no light container, danger or good roles to check; its text, accent, tertiary and outline values are above.

## Reproducing

The ratios come from this formula over the hex values in the tables (the script is not committed; it is twelve lines):
`L = 0.2126 R + 0.7152 G + 0.0722 B` with `c = c/255; c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)^2.4`, ratio
`(L1 + 0.05)/(L2 + 0.05)`. The generator in migration step 1 should carry this as a test, so a chosen palette is gated by it.

## Not verified

Screens were not rendered in either app; pressed and focus states, disabled colours and text over art or images were not
measured; dark-palette ratios were not computed; only the pairs listed were checked.
