# Changelog

## v1.4.0 — Dryer Error & Status Badge, Appearance Consolidation & Audit Fixes

### Added
- **Live Dryer Error & Status Badge (matching `ace.html`):** `#dryerBadge` now renders ACEPRO's live `dryer.status` instead of collapsing non-`drying` states into `Dryer: Stop` — showing a red **`Dryer: ERROR`** / **`Dryer: FEHLER`** badge on `error`/`fault` (with per-unit labels like `ACE 2 ERROR` in multi-ACE setups) and a warning **`Dryer: <STATUS>`** badge for intermediate states (e.g. `heating`, `cooling`).
- **Consolidated Appearance Settings & Header Pill Polish:** Moved the **English / Deutsch** language selector into **Settings → Appearance**, styled **`Nozzle: 0.4 mm ▾`** as a matching rounded green pill with even spacing (removed `min-width: 148px` gap on header dropdowns), and expanded **"Did you know?"** tips to **26** bilingual entries.
- **Updated Screenshots:** Refreshed screenshots and added `11_mainpage_lightmode.png`.

### Fixed
- **Upload Modal Button Locking & `slot_action_done` Cleanup:** `setModalProgress()` now disables the real modal action button IDs (`btnModalUploadOnly`, `btnModalSendPrint`, `btnModalExportGcode`, `btnModalApplyLocal`), and `_msg_slot_action()` always emits `slot_action_done: True` in `finally:` so Load/Unload animations never hang on errors or busy locks.
- **Unload Filament Path & Tips Language Refresh:** Unloading when the extruder is empty no longer illuminates the `HUB → EXTRUDER` link, and switching `EN ↔ DE` immediately refreshes the currently displayed tip.
- **Cleanup & Test Isolation:** Removed duplicate `renderPresetRulesModal()` blocks and 16 unused i18n keys, reused `filterSpoolmanChoices()`, replaced inline `border-radius:8px` with `var(--radius-sm)`, and patched legacy config paths in `test_postprocess.py` (`177 / 177` tests passing).

## v1.3.8 — Compact Filament Path Bus, Extruder Temp, Remaining Print Time & "Did you know?" Tips

### Added
- **Compact `ACE SLOT BAY` Header & Live Filament Path (`HUB ── EXTRUDER`):**
  - Renamed the slot bay heading to **`ACE SLOT BAY`** (EN & DE) and placed the centered **`HUB ● ── EXTRUDER · 210°/210°C ●`** nodes right in the same header row next to `Preset Rules` and `Sync → Orca`.
  - Queries `filament_switch_sensor filament_runout_rdm` (Hub) and `filament_switch_sensor filament_runout_nozzle` (Extruder) directly inside `/printer/objects/query` — with automatic fallback to `save_variables.ace_filament_pos` on Kobra 3 configs without an RDM sensor.
  - Draws a tight, scalable SVG bus overlay across 1–4 ACE units (`T0–T3` to `T0–T15`) with a contrast halo so black filaments stay visible on Dark/OLED and white filaments on Light themes.
  - Clicking **Load**, **Unload**, or **Full Unload** immediately shows an animated directional flow along the path, a status badge (`Loading T<n>…` / `Unloading T<n>…`), and fast-polls status every `1.3 s` until `slot_action_done`.
- **Live Extruder Temperature & Remaining Print Time:**
  - Displays live `extruder` temperature/target inside the **`EXTRUDER`** node (`210°/210°C` or idle `26°C`).
  - Queries `display_status`, `virtual_sdcard`, and cached `/server/files/metadata` `estimated_time` so the header print badge shows live remaining time while printing (e.g. `Printing · 1h 24m left` / `Druckt · 1h 24m`).
- **Clearer Print-Intercept Progress Copy:** Updated `ui.progress.send_sub_intercept` and `ui.progress.handoff` so it is clear that OrcaSlicer begins uploading to the printer only after `Map · Check · Send` closes.
- **"Did you know?" Tips & New `Settings → Tips` Tab:**
  - Added **21 bilingual (EN/DE) tips** covering plugin features, `KOBRANEST`, Spoolman, `Refresh`, GitHub/Discord support, and OrcaSlicer plugin updates — displayed randomly on every loading screen without immediate repeats.
  - Added a dedicated **`Tips` / `Tipps`** tab inside **Kobra-Van-Kenorca Settings** with a counter (`Tip X / 21`) and **`Next Tip`** button.

## v1.3.7 — Streamed 300s Upload, OLED Theme, Unified Accent Buttons & Preset Color Rules

### Added
- **Streamed Moonraker Upload (`300s` Timeout & Live Progress Bar):** Upgraded `MoonrakerClient.upload_gcode()` from blocking `urllib.request.urlopen(..., timeout=30.0)` to stdlib `http.client.HTTPConnection` / `HTTPSConnection` with a `300s` timeout, **64 KB** `memoryview` chunked streaming, and live `30% → 90%` **MB / % / KB/s** progress updates (plus `Moonraker processing {mb} MB…` when finalizing). In OrcaSlicer's Print-Intercept flow (`is_modal_bridge=True`), the bar now clearly signals handoff (`90%`).
- **`OLED` Theme Mode:** Added true-black **`OLED`** mode (`#000000` background) alongside `Auto`, `Dark`, `Light`, and `KobraOrca` — combinable with all 8 accent color schemes.
- **Generic Material Rules Checkbox in `Preset Rules`:** Added a one-click checkbox to add/remove default Generic rules for the 10 common filament types (`PLA`, `PETG`, `ABS`, `TPU`, `ASA`, `PA`, `PA-CF`, `PC`, `PLA-CF`, `PVA`).
- **Color Criterion in `Preset Rules`:** Added an optional `Color` field (`#prRuleColorInput`) with native `<input type="color">` picker (`#22c55e` default) supporting exact/tolerant hex matching (RGB distance ≤ 45) and DE/EN color names (`+30` specificity points, beating material-only rules).
- **Future-Proof Orca Slot Color Hooks:** `sync_ace_slots_to_orca_project()` now also probes `set_slot_colour` / `set_slot_color` / `set_filament_colour` so colors will sync automatically once OrcaSlicer resolves Issues #17297 / #17357.

### Fixed
- **Spoolman Bar Disappearing With 0 Spools:** Fixed `enrich_ace_status_with_spoolman()` so a reachable Spoolman server with `0` spools stays `connected=True` on cached polls instead of hiding `#spoolmanLogicBar`. Error responses now reset `_spoolman_cache_ts` to `0.0`.
- **Unified Accent Button Styling (No Teal Override):** Raised button selector specificity (`html body button`, without `!important`) so OrcaSlicer's WebView stylesheet no longer forces teal backgrounds on secondary/danger buttons; aligned `--btn-sec-*`, `--ok`, and `--badge-ok-*` across all 8 color schemes and made `Dryer Stop` (`button.danger`) red-tinted.

## v1.3.6 — Header Nozzle Switcher, Mapping `T<n>` Labels & Redesigned Spoolman Manager

### Added
- **Header Nozzle Diameter Switcher (`Nozzle: 0.4 mm ▾`, No Klipper Macro Needed):**
  - Change `[extruder] nozzle_diameter` directly from the top status bar (presets `0.2`–`1.0 mm` + custom `0.1–2.0 mm`) via Moonraker's config file API (`/server/files/config/...` + `/server/files/upload` with `root=config`) and `/printer/firmware_restart`.
  - Automatically follows `[include ...]` files from `printer.cfg` (e.g. `printer_KS1.cfg`, `user.cfg`), preserves comments and `#*# SAVE_CONFIG`, blocks during active prints, shows an in-app **FIRMWARE_RESTART confirmation dialog** before applying, and refreshes live status after restart.
- **Physical Tool Numbers (`T<n>`) in Mapping Dropdown:** Both the target slot trigger button and dropdown options in `Map · Check · Send` now prefix physical slot numbers (e.g. `T4 · ANYCUBIC Spring Leaf`, `T2 · PETG`).
- **Collapsible Spoolman Manager & Full-Color Spool Icons:**
  - All 5 sections in **Spoolman Logic — SKU & Slot Manager** are now collapsible accordions (collapsed by default on open; auto-opens **Change Active Spool** from `Change Spool`, **Manual Slot** from `Edit Slot → Manual Slot` / `Manual Slot`, and **Setup Guide** from `Setup Guide`).
  - **Setup Guide** summary now shows a live **`✓ All Setup`** (green) or **`⚠ Not Setup`** (orange) status badge even while collapsed.
  - Clearer section naming (**Change Active Spool**, **Stored in SKU Translator**, **Add to SKU Translator**, **Manual Slot**) and unified neutral rows with a larger **`28×28 px` always-full filament spool SVG icon** across all Spoolman lists.

### Fixed
- **`upload_gcode()` Timeout Handling:** Removed undefined `retry_on_timeout` reference in `MoonrakerClient.upload_gcode()` timeout handler so upload timeouts abort cleanly without `NameError`.

## v1.3.5 — Orca-Referenced Live Flush Multiplier, Always-Visible Setup Guide & Toolchange Hardening

### Added
- **OrcaSlicer Base Reference for Live Flush (`Flush: …× ▾`):** Automatically reads `; flush_multiplier` from the active sliced G-code (e.g. `1.3× (Orca)`) and scales the header readout and presets around that real Orca value while computing the exact Klipper ratio (`0.0–5.0`) under the hood.
- **Always-Visible Header Control & Inline Setup Guide:** `Flush: …× ▾` is now always visible whenever Moonraker and ACE are online. If `[gcode_macro ACE_SET_PURGE_AMOUNT]` is not yet installed, clicking the gray badge opens a compact setup card with **Copy Klipper Macro** and **Open Setup in Settings**, recommending `spoolman_logic.cfg` (or `ace.cfg` / `printer.cfg` if not using Spoolman).
- **Console Echo in Klipper Macro Snippet:** Updated the copyable `[gcode_macro ACE_SET_PURGE_AMOUNT]` template in **Settings → Behavior** and `USER_GUIDE.md` with an `ACE Live Flush: ...` console message whenever the live multiplier differs from `1.0`.

### Fixed
- **Mid-Toolchange HTTP Timeout & Double-Send Prevention:** `MoonrakerClient.set_live_flush_multiplier()` now uses a `90s` timeout (`timeout=90.0`) so changes sent during a running 45–60s ACE toolchange wait cleanly for Klipper's G-code queue without timing out, and `send_gcode()` disables timeout fallback retries (`retry_on_timeout=False`) to prevent duplicate G-code execution across ports.

## v1.3.3 — Manual Slot Lock Fixes, Auto ACE Metadata Sync & Selection Feedback

### Added
- **Edit Slot → Manual Slot Lock Shortcut:** Added a **`Spoolman: Manual Slot Lock (T<n>)…`** button inside the **Edit Slot** modal (when Spoolman is enabled and slot is `T0–T7`) that jumps straight to **Manual Slot Lock**, pre-selects the slot and any existing lock/spool, and focuses the spool search input.
- **Auto `ACE_SET_SLOT` Sync on Manual Slot Lock (Non-RFID):** When locking a non-RFID slot (`rfid=False`) to a Spoolman spool via `SPOOLMAN_MANUAL_SLOT`, the plugin automatically extracts **Color**, **Material**, and **Nozzle Temp** (explicit Spoolman temp or material default) and sends `ACE_SET_SLOT` *before* `SPOOLMAN_MANUAL_SLOT`, so Klipper's **Endless Spool** and `Map · Check · Send` immediately know the filament metadata without leaving it on `Unknown`. Real RFID slots and lock clears (`ID=0`) are left untouched.
- **Inline Feedback Banner in Manual Slot Lock:** Added `#smManualSlotFeedback` (`sm_modal_feedback`) to show live sending, success (including synced material/color/temp), and error states directly inside the modal.
- **Clear Selected State in Colored Spoolman Pickers:** The active selection across **SKU Mapping**, **Manual Slot Lock** (including `0 — Clear manual lock`), and **External Spool** pickers now shows a solid white check circle (`.slot-swatch-ring.is-checked`), a high-contrast **`✓ Selected`** / **`✓ Gewählt`** pill badge, and a double-contrast border ring.

### Fixed
- **Manual Slot Lock Display & Matching:** `enrich_ace_status_with_spoolman()` now passes `manual_slot_spools` into `match_spoolman_to_slots()` so slots locked via `SPOOLMAN_MANUAL_SLOT` immediately match and display their assigned Spoolman spool (while still guarding against stale locks if a different RFID spool is inserted).
- **Manual Slot Dropdown Highlight:** `pickSmManualSlot()` now updates `.is-selected` and `aria-selected` on the slot selector options.

## v1.3.2 — Live Flush Multiplier, Colored Spoolman Picker & `ACE_CHECK_PRINT_TOOLS` Fix

### Added
- **Live Flush Multiplier (`Flush: 1.0× ▾`, Mid-Print Adjustable):**
  - When Klipper's `gcode_macro ACE_SET_PURGE_AMOUNT` exposes `live_multiplier`, a live **`Flush: 1.0× ▾`** dropdown appears in the header (presets `0.5×`–`2.0×` plus custom `0–3.0` input) that updates `live_multiplier` mid-print without pausing (`SET_GCODE_VARIABLE ... allow_while_printing=True`) and takes effect from the next toolchange.
  - Automatically resets `live_multiplier` back to `1.0` when starting a new print via the plugin, and includes a collapsible setup card with status detection (`✓ Active` / `Optional — not detected`) and a copy button under **Settings → Behavior**.
  - **Optional Klipper Macro (`printer.cfg` or included `user.cfg`):**
    ```ini
    [gcode_macro ACE_SET_PURGE_AMOUNT]
    rename_existing: _ACE_SET_PURGE_AMOUNT_BASE
    variable_live_multiplier: 1.0
    gcode:
      {% set mult = printer["gcode_macro ACE_SET_PURGE_AMOUNT"].live_multiplier|float %}
      {% set p_len = (" PURGELENGTH=%.2f" % (params.PURGELENGTH|float * mult)) if 'PURGELENGTH' in params else "" %}
      {% set p_spd = (" PURGESPEED=" ~ params.PURGESPEED) if 'PURGESPEED' in params else "" %}
      {% set p_ins = (" INSTANCE=" ~ params.INSTANCE) if 'INSTANCE' in params else "" %}
      _ACE_SET_PURGE_AMOUNT_BASE{p_len}{p_spd}{p_ins}
    ```
    Add this block to `printer.cfg` (or an included file such as `user.cfg` placed after `[ace]` / `ace*.cfg`) and run `FIRMWARE_RESTART`. Every `ACE_SET_PURGE_AMOUNT PURGELENGTH=...` command in the sliced G-code is scaled dynamically by `live_multiplier` while preserving `PURGESPEED` and `INSTANCE`.
- **Searchable Colored Spool Lists (`Spoolman Logic`):** Replaced floating dropdowns in **Add / Update SKU Mapping** and **Manual Slot Lock** with inline search inputs and colored filament swatch listboxes matching the active spool colors.

### Fixed
- **`ACE_CHECK_PRINT_TOOLS` Refusal on Remapped Tools:** `process_gcode()` now also remaps OrcaSlicer's `; filament used [mm] = ...` summary line to the physical ACE target slots (accumulating shared slots and clearing unused source slots), with full reversibility via `@ORCA_REVERSIBLE_META` (`origFilamentUsedMm`). Prevents false `beyond the ACE tools` / empty-slot aborts when e.g. Orca filament `T5` or `T8` is mapped to physical slot `T2` or `T7`.

## v1.3.1 — Host Permission Reduction & External Spool Control Bar

### Added
- **External Spool Control Bar (ACE Pro OFF):** When ACE Pro is turned off via `⏻`, a dedicated **External Spool** control bar appears in the `⚕ Kobra` tab with print-safety-guarded actions for **Load Filament** (`LOAD_FILAMENT`), **Unload Filament** (`UNLOAD_FILAMENT`), **Extrude +50mm** (`INSERT_EXTRUDE_50`), **Cut Tip** (`CUT_TIP`), and **Cooldown** (`M104 S0`), while disabling `Sync → Orca` for inactive ACE slots.
- **Upfront Printer Host Discovery & Port-80 Fallback Cache:** Reads the active OrcaSlicer printer preset's `print_host` during `register_capabilities()`, includes bare host entries in `_build_host_permission_urls()` to reduce repeated first-run permission prompts, and caches the working port-80/7125 Moonraker URL per profile.

## v1.3.0 — OrcaSlicer Filament Sync, Backup & Transfer, Header Endless Spool & Loading UX

### Added
- **`Sync → Orca` & `Preset Rules` (`Preset-Regeln`):** Syncs non-empty ACE Pro slots (`T0`–`T15`) directly to OrcaSlicer's project filament slots (`1`–`16`) using a strict 3-tier priority cascade:
  1. **Spoolman Extra Field (`orca_preset` / `orca_filament_preset` / `orca_profile` / `slicer_preset`)** — spool-level override takes precedence over filament-level default.
  2. **Plugin Translation Layer (`Preset Rules`)** — searchable modal (`#presetMappingModal`) listing installed OrcaSlicer filament presets (filtered by compatibility with the active printer) to map **Vendor / Material / SKU / Nozzle** to exact presets.
  3. **Generic Default Fallback** — safely selects the compatible generic/system preset for the slot's material without guessing arbitrary user presets.
- **Inline Sync Feedback:** Displays a live status badge directly in the Slot Bay header showing synced slots, active tier (`spoolman` / `rule` / `default`), or any host API errors.
- **Settings Backup & Transfer (`Settings → Paths`):** Export and import printer profiles, `Preset Rules`, and behavior/appearance settings as dated JSON files (`backup.YYYY-MM-DD.json`) saved to `<storage>/backups/` (with Moonraker API keys stripped by default unless opted in), plus a **Copy JSON** option and a **Backups:** entry in *Resolved Runtime Paths*.
- **Header Endless Spool Dropdown (`Endless Spool: ... ▾`):** Click the Endless Spool badge directly in the top status bar to switch between **Off / Exact / Material / Next Slot** in Klipper anytime (including mid-print).
- **Instant Calculating & Upload Progress Overlay (`Map · Check · Send`):** Opens the Pre-Print window immediately with a centered **Calculating…** screen before G-code post-processing completes, and displays stage progress (**Calculating → Sending → Finalizing**) when uploading or printing.
- **Automatic `staged_gcode/` Cleanup:** Prunes old staged G-code files and `.meta.json` sidecars during staging and wipes temporary staged files cleanly on OrcaSlicer exit / plugin reload.
- **Beginner-Friendly User Guide (`USER_GUIDE.md`):** Reorganized step-by-step documentation with 12 light & dark mode UI screenshots under `assets/screenshots/`.

### Fixed
- **Spool Manager Window:** `Open Spool Manager` now opens Spoolman in a dedicated non-modal OrcaSlicer floating window (`Spoolman — Kobra-Van-Kenorca`) with its own native close button (`✕`) so the main `⚕ Kobra` tab is never hijacked, and refreshes Spoolman status automatically on close.
- **Dryer Live Status Refresh:** Extended post-command polling to `(0.8, 2.2, 4.5)` seconds for both dryer start and stop so Klipper/ACE status updates reliably without clicking Refresh.
- **Input & Concurrency Hardening:** Added strict slot-index (`0..MAX_ACE_SLOTS-1`) and length (`1..1000 mm`) validation on manual slot edits/actions, fixed a popup-close race condition, and isolated background-thread sleep mocks in CI tests.

## v1.2.3 — OrcaCloud Release Publisher Fix

### Fixed
- **OrcaCloud Release Workflow (`publish-orcacloud.yml`):** Switched multipart `metadata` upload from `curl -F` to `curl --form-string` (so semicolons `;` in release notes no longer truncate JSON payloads) and used UTF-8-safe `jq` string slicing for the changelog field.

## v1.2.2 — Behavior Settings, Unified Risk Gate & Auto-Match Fallback

### Added
- **New `Behavior` (`Verhalten`) Settings Tab:** Renamed `Purge & Reserve` to **`Behavior`** (`Verhalten`) and added two configurable options:
  - **Run Auto-Match automatically when loading G-code** (default: **Off** — preserves pre-configured 1:1 slicer slots until you click **Auto-Match**).
  - **Require 'I accept the risk' confirmation for warnings** (default: **On** — when turned off, nozzle and material mismatch warnings remain visible without blocking upload or printing).
- **Auto-Match Sliced-Slot Fallback:** When no compatible configured slot matches, **Auto-Match** falls back to the original sliced slot (`T<n>`) if it is not `empty` and still unassigned.

### Changed
- **Unified `I accept the risk` Gate:** Combined **Nozzle Size Mismatch** and **Material Mismatch** into a single compact footer warning box with one shared **`I accept the risk`** (`Risiko akzeptieren`) checkbox.

## v1.2.1 — Bugfixes, Manual Slot Editor & Nozzle Size Check

### Added
- **Manual ACE Slot Editor (`ACE_SET_SLOT`):** Added a tactile edit icon button on each slot card in the main ACE Pro Slot Bay opening `#slotEditModal` with color picker, `#RRGGBB` hex input, 10 color swatches, material presets (`PLA`, `PLA+`, `PETG`, `ABS`, `ASA`, `TPU`, `PVA`, `HIPS`, `PC`, `PA`), nozzle temperature (`1–300°C`), and **Mark Empty** (`ACE_SET_SLOT EMPTY=1`) — saved persistently to Klipper `save_variables`.
- **Nozzle Size Safety Check (`printer.cfg` vs. OrcaSlicer):** Reads `nozzle_diameter` from both the sliced G-code and Moonraker's `configfile.settings.extruder.nozzle_diameter`, displays the nozzle in `Est. Time & Layers`, and blocks upload/print with a compact footer confirmation gate (`I accept the risk`) when sizes differ.

### Fixed
- **Strict `ace_state.endless_spool_next_tool` Support (ACEPRO PR #52):** Honors `-1` from newer ACEPRO drivers instead of falling back to local prediction, adds an **`∞ Backup`** badge on the target backup slot card in the main window, and extends post-upload live refresh delays (`1.0s`, `4.0s`, `10.0s`) so the active backup updates after print start.
- **Copy Button Icon Preservation (`copyTextValue`):** Preserves the `<svg>` icon inside the **Open Spool Manager** button when showing temporary copy feedback and restores the original localized label cleanly via `t(i18nKey)`.
- **Immediate Language Switch in Spoolman UI (`applyTranslations`):** Re-renders the **Spoolman** logic bar and (when open) the **SKU Manager** modal immediately upon switching between English and German.
- **Stricter SKU Input Sanitization (`_msg_spoolman_macro`):** Strips `\`, `;`, `{`, and `}` in addition to quotes and newlines before passing SKU strings to Klipper macros.
- **Clean File Closing in Unit Tests:** Fixed two unclosed `open(...)` calls in `test_postprocess.py` to prevent `ResourceWarning`s.

### Changed
- **Compact `Map · Check · Send` Footer Alerts & Inspect Icon:** Moved both **Nozzle Size Mismatch** and **Material Mismatch** gates into compact single-row footer banners with `I accept the risk` checkboxes directly above the lock notice, and replaced the large footer inspect button with a compact magnifying-glass icon button inside the `Usage & Purge` card.
- **Code Cleanup & Modular Refactoring:**
  - Decomposed `process_gcode()`, `MoonrakerClient.normalize_ace_status()`, and `renderMappingTable()` into focused helper functions without changing any features or behavior.
  - Removed dead Python/JS helpers, obsolete DOM lookups, duplicate CSS rules, and 21 unused EN/DE translation keys (548 synchronized keys remaining).

## v1.2.0 — Endless Spool, Spoolman Logic Manager & Live Setup Health Check

### Added
- **Endless Spool Control & Backup Prediction:**
  - Added live **`Endless Spool: Off / Exact / Material / Next Slot`** badge in the top connection tile and active-slot **`↻ Backup (...)`** indicator in the main ACE Pro Slot Bay.
  - Added **Endless Spool** toggle & match-mode selector (**Exact**, **Material**, **Next Ready**) in `Map · Check · Send` (applied to Klipper only on **Upload Only** / **Upload & Start Print**), plus `↻ Backup: T<n>` badges and multi-spool deficit coverage checks.
- **Spoolman Logic Bar & SKU / Slot Manager:**
  - Added a dedicated **`Spoolman:`** bar below the Dryer bar (visible when Moonraker & Spoolman are connected) with the live active spool badge (`GET /server/spoolman/spool_id`), searchable **Change Spool** (`SET_ACTIVE_SPOOL`), **Eject Spool** (`CLEAR_ACTIVE_SPOOL`), **Open Spool Manager** (`/?group=material`), **SKU Manager**, and **Setup Guide**.
  - Built interactive **`MAP_SKU` / `UNMAP_SKU` / `SPOOLMAN_MANUAL_SLOT`** UI listing `save_variables.sku_map` entries with Spoolman colors, remaining weights, non-numeric Spoolman filament picker, and loaded ACE RFID quick-fill chips.
  - Added `save_variables.sku_map` fallback matching in `match_spoolman_to_slots()` and explicit **`SKU:`** prefixes on slot cards.
- **Live `spoolman_logic.cfg` Setup Health Check & Guide:**
  - Added `MoonrakerClient.query_spoolman_logic_health()` checking Moonraker `[spoolman]`, Klipper `[save_variables]`, and all 6 required `spoolman_logic.cfg` macros, rendered as a live green/warning status box at the top of the **Setup Guide** and **Guide** modals.
  - Added step-by-step `spoolman_logic.cfg` & mapping instructions to `README.md`, `USER_GUIDE.md`, and the in-app Guide (linking to `https://github.com/Kobra-S1/ACEPRO/tree/dev/config`).
- **Automated Version Sync & Release CI:**
  - Added `scripts/bump_version.py` and updated `.github/workflows/ci.yml` / `publish-orcacloud.yml` so GitHub releases automatically sync `# version = "..."` across all 4 Orca Cloud platform builds.

### Fixed
- **Multi-Object `Map · Check · Send` Auto-Close:** Prevented `_send_state_and_live_status()` from invalidating or closing an open `WINDOW_MODAL` session on multi-object projects and ignored ephemeral `.OrcaSlicer.upload.*` filenames in model-mismatch checks.
- **Warning Summary & Deficit UI:** Added hover tooltips on the mapping summary badge and `Send Print` warning indicator, plus red highlight on the `"Short by X g"` deficit prefix when a backup spool covers the remaining print.
- **In-App Guide URL:** Fixed Guide link handling inside OrcaSlicer's WebView by copying the GitHub `USER_GUIDE.md` URL cleanly instead of navigating away from the plugin UI.

## v1.1.3 — Safe Cancel, Single-Prompt Upload & Slot UI Polish

### Fixed
- **Cancel / Close in `Map · Check · Send` No Longer Starts Printing:** Updated `_abort_pipeline_result()` and `KobraS1AcePostProcessCapability.execute()` to abort via `orca.ExecutionResult.failure(orca.PluginResult.FatalError, ...)` instead of `ExecutionResult.skipped(...)` (which OrcaSlicer 2.5+ treats as "continue upload & print"). Cancelling, closing the modal, `ready_timeout`, `on_unload`, and `ctx.cancelled()` now reliably stop the PrintHost upload without starting a print.
- **Prevented Duplicate `Map · Check · Send` Popup on `Upload & Start Print`:** Automatically deduplicates repeated `KobraVanKenorca_PostProcess` entries in process presets (`slicing_pipeline_plugin`) and adds a post-processing idempotency guard so saved presets or `.3mf` projects with duplicate entries only open `Map · Check · Send` once per export.

### Changed
- **Unified `Printer:` Status Badge:** Uses `Printer: <state>` consistently in both English and German (preserving live Klipper `print_stats` states such as `printing`, `complete`, `standby`, `paused`).
- **`Auto-Feed` Slot Button:** Renamed `Assist ON/OFF` (`Assist EIN/AUS`) to **`Auto-Feed`** in English and German; highlights green when active and uses the same neutral button style as `Load` / `Unload` when off.

## v1.1.2 — External Spool & Spoolman Auto-Tracking, Klipper ACE Power Toggle (`⏻`), Multi-Dryer & Stability Fixes

### Added
- **Live Klipper ACE Power Switch (`⏻`):** Toggle Klipper's `output_pin ACE_Pro` (`SET_PIN PIN=ACE_Pro VALUE=0/1`) directly via the power icon button next to the connection status pill in the top bar (or from the `Map · Check · Send` checkbox) with automatic live status follow-up refreshes and active-print safety locking (unlockable via **Unlock**).
- **External Spool Mode with Optional Spoolman Auto-Tracking:**
  - Automatically detects disabled or offline ACE units and switches the top connection badge to **`ACE Pro OFF (External Spool)`**, **`ACE Connecting…`**, or **`ACE Disconnected`**, dimming and locking both the Slot Bay and ACE Dryer bar.
  - Inside **`Map · Check · Send`**, replaces ACE slot dropdowns/actions with an **External Spool** selector offering **External Spool (No Tracking)** *(works completely without Spoolman)* or any active **Spoolman** spool with real remaining-weight prediction, syncing the selected spool via `POST /server/spoolman/spool_id` and injecting reversible `SET_ACTIVE_SPOOL ID=<n>` lines after `G9111` / `T<n>` so spool tracking persists even with `spoolman_logic.cfg`.
- **Per-Unit Multi-Dryer Countdown & Temperatures:** Displays independent target temperatures and remaining drying times per ACE unit (`Dryer: ACE 1 47°C (239.4 min) · ACE 2 48°C (240 min)`).

### Fixed
- **External Spool & Out-of-Range Extruder Handling (`T4` on 1-ACE setups):** Respected `output_pin ACE_Pro = 0` (`ace_pro_enabled`) across post-processing, upload safety gates, and UI; probes live Klipper status once on `SlotBoundsError`, bypasses ACE checks/`ACE_SET_PURGE_AMOUNT` when ACE is off, and opens **`Map · Check · Send`** for interactive prints (`host != "File"`) instead of aborting OrcaSlicer with a hard error dialog.
- **Instant Hardware `Unlock` / `Lock` Button:** Fixed `toggleHardwareLock()` throwing a `ReferenceError` (`renderSlotBay` → `renderSlots`) so slot, dryer, and ACE power controls unlock immediately during active prints without switching tabs, and prevented accidental text selection when double-clicking the safety banner.
- **Marketplace Scanner Size Limit (< 1 MB):** Compressed the embedded logo data URI and trimmed redundant CSS comments so the packaged plugin scripts stay under 1 MB.

## v1.1.1 — UI Polish, ACE Slot Control Upgrades & Sync/Export Fixes

### Fixed
- **Direct Preview-to-Print Safety Gate:** Fixed false `superseded by newer slice` blocks when printing directly from OrcaSlicer Preview.
- **Reload G-Code from Slicer:** Reliably switches back from manually browsed (`Browse .gcode`) or unloaded files to the active OrcaSlicer Preview slice.
- **Export `.gcode` Dialog:** Added destination folder & filename picker (defaulting to `~/Downloads` with `Downloads` / `Plugin Folder` quick presets and automatic sandbox fallback) on Linux/macOS where WebView blob downloads were ignored.
- **Usage Breakdown `(i)` Popover:** Removed duplicate native browser tooltip overlapping the styled filament consumption popover.

## v1.1.0 — Tab Icon, Slot Bay Upgrades & Hardware Unlock

### Changed
- **Tab Name (`⚕ Kobra`):** Updated `PLUGIN_TAB_NAME` from `KoVaCa` / `Kobra` to `⚕ Kobra` (inline symbol instead of an external SVG tab icon).
- **Streamlined Pre-Print Toggles:** Removed unused `Bed Leveling (G31)` and `Force Initial Purge`; clarified `Skip Purge` tooltip (`K3/K3M only — KS1/KS1M G9111 always uses Smart Skip`).
- **Compact Status Bar & Multi-ACE Temperature:** Added per-unit `ACE Temp` telemetry alongside `Humidity` in the Dryer bar.

### Added
- **Slot Bay Upgrades:** Replaced `+Feed` / `-Retr` with Feed Assist toggle (`Assist ON` / `Assist OFF`), added `Full Unload` (`ACE_FULL_UNLOAD`) with mandatory confirmation warning, live `SHIFTING` state display, and instant **Unlock / Lock** hardware override during active prints.

## v1.0.2 — Tab Rename

### Changed
- Renamed the OrcaSlicer tab from `KoVaCa` to `Kobra`.

## v1.0.1 — UI Cleanup & Compatibility Clarification

### Changed
- Removed unused `G31` Bed Leveling toggle from the pre-print dialog and flush audit.
- Clarified supported models (`Kobra S1`, `Kobra S1 Max`, `Kobra 3`, `Kobra 3 Max` on Vanilla/Tunneled Klipper) and noted that `Kobra X` and `Kobra 2 Pro` are not supported.

## v1.0.0 — Initial Public Test Release

### Added
- Initial `1.0.0` release of Kobra-Van-Kenorca (`KoVaCa`) with live `T0`–`T15` ACE Pro slot mapping, flush-to-purge post-processing, optional Spoolman remaining filament prediction, multi-unit dryer control, multi-printer profiles, and `Auto` / `Dark` / `Light` / `KobraOrca` themes.
