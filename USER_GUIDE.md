# Kobra-Van-Kenorca (`⚕ Kobra`) — User Guide

> **Compatibility:** Works with **Vanilla Klipper** or **Tunneled Vanilla Klipper** (via Moonraker) on **Anycubic Kobra S1, Kobra S1 Max, Kobra 3, and Kobra 3 Max** with **ACE Pro** (1–4 units, slots `T0`–`T15`).  
> Stock Anycubic firmware / Rinkhals without Vanilla/Tunneled Klipper, as well as Kobra X and Kobra 2 Pro, are not supported.

![Kobra-Van-Kenorca Main Tab (Dark Mode)](assets/screenshots/10_mainpage_darkmode.png)

---

## Where to Start?

New to the plugin? **You only need Section 1 to print.** Everything else is optional and can be enabled whenever you need it:

- **Essential (3 Minutes):**
  1. [Quick Start — Your First Print](#1-quick-start--your-first-print-3-minutes)
  2. [Sync ACE Filaments to OrcaSlicer (`Sync → Orca` & `Preset Rules`)](#2-sync-ace-filaments-to-orcaslicer-sync--orca--preset-rules)
- **Everyday Usage:**
  3. [The `⚕ Kobra` Tab — Slot Bay, Manual Edit & Dryer](#3-the--kobra-tab--slot-bay-manual-edit--dryer)
  4. [`Map · Check · Send` & Endless Spool](#4-map--check--send--endless-spool)
- **Optional Power Features:**
  5. [Spoolman Integration (`spoolman_logic.cfg` & Popup Manager)](#5-optional-spoolman-integration-spoolman_logiccfg)
  6. [External Spool Mode (ACE Pro OFF)](#6-optional-external-spool-mode-ace-pro-off)
  7. [Settings, Behavior & Backup / Transfer (Export & Import)](#7-settings-behavior--backup--transfer-export--import)
  8. [FAQ & Troubleshooting](#8-faq--troubleshooting)

---

## 1. Quick Start — Your First Print (3 Minutes)

### Step 1: Install & Connect
1. Install and enable **`Kobra-Van-Kenorca`** in **OrcaSlicer 2.5.0+**. A new **`⚕ Kobra`** tab appears in OrcaSlicer's top bar.
2. Open **`⚕ Kobra` → Settings → Connection**:
   - Enter your printer's **Moonraker URL** (for example `http://192.0.2.10:7125` or `http://printer.local`).
   - *(Optional)* Enter your **Spoolman URL** (e.g. `http://192.0.2.10:7912`) if you use Spoolman.
   - Click **Connect & Load Status**.

<!-- SCREENSHOT 01: Settings -> Connection modal showing Moonraker URL, optional Spoolman URL, and green Connected status -->
![Settings — Connection Setup](assets/screenshots/01_settings_connection.png)

### Step 2: Slice & Print
1. Slice your model in OrcaSlicer's **Preview** tab as usual.
2. Click **Print** — **`Map · Check · Send`** opens immediately with a **Calculating…** loading screen while purge volumes are computed (no print is sent yet).
3. Verify which physical ACE slot (`T0`–`T15`) is assigned to each sliced filament, check the live preview colors, and click **Upload & Start Print** (a live progress bar shows **Calculating → Sending**).

<!-- SCREENSHOT 02: Map · Check · Send window showing Slicer extruders mapped to physical ACE slots + live 3D thumbnail -->
![Map · Check · Send Pre-Print Dialog](assets/screenshots/02_map_check_send.png)

> **Tip:** You can also open `Map · Check · Send` manually at any time from the **`⚕ Kobra`** tab via **Prepare & Send**, or export a patched file offline via **Export .gcode...**.

---

## 2. Sync ACE Filaments to OrcaSlicer (`Sync → Orca` & `Preset Rules`)

Instead of manually picking every filament profile in OrcaSlicer before slicing, click **`Sync → Orca`** in the **ACE Pro Live Slot Bay** header to populate OrcaSlicer's project filament slots (**T0–T7**) directly from your loaded ACE slots.

<!-- SCREENSHOT 03: Main tab ACE Pro Slot Bay header showing Preset Rules button, Sync -> Orca button, and green Synced status badge (modal closed) -->
![ACE Pro Slot Bay — Sync to Orca](assets/screenshots/03_sync_to_orca_bay.png)

### How Preset Matching Works (3-Tier Priority)
For each non-empty ACE slot, the plugin selects the OrcaSlicer filament preset strictly in this order:

1. **Spoolman Extra Field (Highest Priority):**  
   If a matched Spoolman spool/filament has an extra field named `orca_preset` (also supports `orca_filament_preset`, `orca_profile`, or `slicer_preset`), that exact OrcaSlicer preset is used.
2. **Plugin `Preset Rules`:**  
   Click **`Preset Rules`** next to `Sync → Orca` to map your own filaments to your custom OrcaSlicer presets. You can match by any combination of:
   - **SKU** *(highest specificity)*
   - **Vendor** (e.g. `Anycubic`, `Kingroon`)
   - **Material** (e.g. `PLA`, `PETG`)
   - **Nozzle** (e.g. `0.4`)
3. **Strict Generic Default Fallback:**  
   If neither a Spoolman extra field nor a rule matches, the plugin falls back strictly to the generic system preset for that material (for example `Generic PLA @System`). It **never guesses** or assigns your custom user presets without an explicit rule.

<!-- SCREENSHOT 04: Preset Rules modal open with an example rule (Vendor/Material/Nozzle -> custom OrcaSlicer preset) -->
![Preset Rules Configuration](assets/screenshots/04_preset_rules_modal.png)

> **⚠️ Known Limitation — Filament Colors Not Yet Synced:**  
> OrcaSlicer 2.5's Python Plugin API does not yet expose a project-level API to set individual filament slot colors without dirtying user presets.  
> Because of this, **`Sync → Orca` syncs the filament presets/profiles only** — slot colors in OrcaSlicer's Filament panel still need to be picked manually until OrcaSlicer adds a slot-color API.

---

## 3. The `⚕ Kobra` Tab — Slot Bay, Manual Edit & Dryer

### Top Status Bar
- **Connection Badge:** Shows live ACE status (`Connected (2xACE2)`, `ACE Pro OFF (External Spool)`, `ACE Disconnected`).
- **Endless Spool Dropdown (`Endless Spool: ... ▾`):** Click directly on the Endless Spool badge in the header to switch between **Off / Exact / Material / Next Slot** in Klipper anytime (even during an active print).
- **Live Flush Multiplier (`Flush: 1.0× ▾`):** Always shown next to Endless Spool when Moonraker & ACE are online. When the optional `[gcode_macro ACE_SET_PURGE_AMOUNT]` wrapper is installed (see [Section 7](#live-flush-multiplier-klipper-macro)), it displays your real sliced Orca `; flush_multiplier` and lets you scale purge lengths live (`0.3×–2.0×` or custom `0–5.0`) mid-print without pausing. If the macro is not detected yet, clicking the gray badge shows a compact setup guide with a one-click copy button.
- **ACE Power Switch (`⏻`):** Toggles Klipper's `output_pin ACE_Pro` (`ON` = green, `OFF` = External Spool).
- **Printer State & Safety Lock:** Displays live `print_stats.state`. While printing, hardware slot buttons are locked to prevent accidental moves — click **Unlock** only for intentional mid-print intervention.

### ACE Pro Slot Cards (`T0`–`T15`)
Each slot card shows material, color, nozzle temp, RFID/Spoolman info, and quick actions:
- **Edit Pencil (`✎`):** Manually set material, color, temperature, or mark a slot empty (`ACE_SET_SLOT`) — ideal for spools without RFID tags.
- **Load / Unload:** Runs `ACE_CHANGE_TOOL TOOL=<n>` / `ACE_SMART_UNLOAD TOOL=<n>`.
- **Full Unload:** Runs `ACE_FULL_UNLOAD TOOL=<n>` after confirmation. **Stay at the printer** to hold and rewind the filament onto the spool so it does not tangle.
- **Auto-Feed:** Toggles ACE Pro feed assist (`ACE_ENABLE_FEED_ASSIST` / `ACE_DISABLE_FEED_ASSIST`).

<!-- SCREENSHOT 05: Close-up of 1-2 ACE slot cards showing RFID badge, Edit pencil icon, Spoolman fill bar, and Load/Unload/Auto-Feed buttons -->
![ACE Slot Card Controls](assets/screenshots/05_slot_card_controls.png)

### ACE Dryer Bar
Start or stop drying per ACE unit or across all units using presets (`PLA 45 °C`, `TPU 50 °C`, `PETG 60 °C`) or custom temperatures within your ACE's `max_dryer_temperature`, with live per-unit `ACE Temp` and `Humidity`.

<!-- SCREENSHOT 06: Dryer bar showing unit selector, presets, live temperature/humidity badges, and Start/Stop buttons -->
![ACE Dryer Bar](assets/screenshots/06_dryer_bar.png)

---

## 4. `Map · Check · Send` & Endless Spool

Inside **`Map · Check · Send`**:
- **Slot Mapping:** Assign each active Slicer extruder to any physical ACE slot (`T0`–`T15`), reuse one slot across multiple extruders, click **Auto-Match** (by material & color), or reset to **1:1 Default**.
- **Nozzle & Material Safety Check:** Warns if the sliced nozzle diameter differs from `printer.cfg` or if a mapped slot holds a different material (e.g. PLA sliced vs. PETG loaded). When risk confirmation is enabled, you must tick **I accept the risk** before sending.
- **Filament Remaining Prediction:** Combines model usage + calculated `ACE_SET_PURGE_AMOUNT` purge volume + startup purge against Spoolman remaining weight.
- **Pre-Print Toggles:**
  - **Bed Leveling:** Injects `G31` if enabled.
  - **Skip Purge:** Sets `SKIP_PURGE_FOR_ALREADY_LOADED_TOOL=1` on `G9111` (for K3/K3M; KS1/KS1M handles Smart Skip natively).
  - **Unload after print:** Sets `PRINT_END CUT_TIP=1` so filament is cut and unloaded automatically at print end.
- **Endless Spool:** Pre-filled from Klipper (`Exact`, `Material`, `Next Ready`). Changing it in `Map · Check · Send` previews green **`↻ Backup: T<n>`** badges live without touching Klipper until you actually click **Upload Only** or **Upload & Start Print**.

---

<a id="3-spoolman-setup--slot--sku-mapping-spoolman_logiccfg"></a>
## 5. Optional: Spoolman Integration (`spoolman_logic.cfg`)

Spoolman is **100% optional**. When configured, it adds remaining-weight bars, pre-print runout warnings, multi-spool selection, and `orca_preset` sync.

### Setup Steps
1. **Moonraker:** Add `[spoolman]` with your Spoolman server URL to `moonraker.conf` and restart Moonraker.
2. **Klipper:** Download [`spoolman_logic.cfg`](https://github.com/Kobra-S1/ACEPRO/tree/dev/config) into your Klipper config folder, add `[include spoolman_logic.cfg]` to `printer.cfg`, and restart Klipper.
3. **Plugin:** Enter your Spoolman URL in **`⚕ Kobra` → Settings → Connection** and click **Connect & Load Status**.

### Built-In Spoolman Bar
When connected, a **`Spoolman:`** bar appears below the Dryer bar:
- **Change Spool / Eject Spool:** Searchable `SET_ACTIVE_SPOOL` and `CLEAR_ACTIVE_SPOOL`.
- **SKU Manager (`MAP_SKU` / `UNMAP_SKU` / `SPOOLMAN_MANUAL_SLOT`):** Link manufacturer RFID SKUs (e.g. `HPL16-107`) to Spoolman IDs or assign non-RFID spools to specific slots.
- **Open Spool Manager:** Opens Spoolman in a **dedicated floating OrcaSlicer window** with its own `✕` close button (and copies the URL to your clipboard). Closing the window automatically refreshes Spoolman status in the main tab.
- **Setup Guide:** Runs a live health check on Moonraker `[spoolman]`, Klipper `[save_variables]`, and all required macros.

<!-- SCREENSHOT 07: Spoolman bar below the dryer showing active spool, SKU count, Change/Eject Spool, SKU Manager, Open Spool Manager, and Setup Guide -->
![Spoolman Bar](assets/screenshots/07_spoolman_bar.png)

### Spoolman Logic — SKU & Slot Manager
Click **`SKU Manager (MAP / UNMAP)`** (or **`Manual Slot`** / **`Change Spool`**) on the Spoolman bar to manage spools directly without typing Klipper macros:
- **Active Spool (`SET_ACTIVE_SPOOL`):** Search and activate a spool by name, vendor, material, or `#ID`.
- **SKU Mappings (`MAP_SKU` / `UNMAP_SKU`):** Link manufacturer RFID SKUs (e.g. `HPL16-107`) to Spoolman IDs — you can pick directly from loaded ACE RFID SKUs.
- **Manual Slot Assignment (`SPOOLMAN_MANUAL_SLOT`):** Assign a Spoolman spool to a physical ACE slot (`T0`–`T15`) when the spool has no RFID tag (also reachable directly via the shortcut inside **Edit (`✎`)**). For non-RFID slots, the plugin automatically writes the spool's **Color**, **Material**, and **Nozzle Temp** to Klipper (`ACE_SET_SLOT`) so Endless Spool and `Map · Check · Send` have full filament metadata.

<!-- SCREENSHOT 07b: Spoolman Logic — SKU & Slot Manager modal open -->
![Spoolman Logic — SKU & Slot Manager](assets/screenshots/07b_spoolman_sku_manager.png)

<!-- SCREENSHOT 07c: Setup Guide / Health Check showing green checkmarks for Moonraker [spoolman], [save_variables], and macros -->
![Spoolman Setup Health Check](assets/screenshots/07c_spoolman_health.png)

---

## 6. Optional: External Spool Mode (ACE Pro OFF)

Turn ACE Pro off using the **`⏻`** switch in the header (or `output_pin ACE_Pro = 0` in Mainsail/Fluidd). The plugin automatically switches to **External Spool** mode:
- ACE slot bounds, empty-slot checks, ACE tool remapping, and `ACE_SET_PURGE_AMOUNT` are bypassed.
- An **External Spool** control bar appears in `⚕ Kobra` with **Load**, **Unload**, **Extrude +50mm**, **Cut Tip**, and **Cooldown** (`M104 S0`) actions.
- In `Map · Check · Send`, choose **External Spool (No Tracking)** or pick any active Spoolman spool so `spoolman_logic.cfg` tracks filament usage automatically.

---

## 7. Settings, Behavior & Backup / Transfer (Export & Import)

Open **`⚕ Kobra` → Settings**:
- **Connection:** Manage multiple printer profiles (Moonraker URL, API key, Spoolman URL, ACE count) and switch printers anytime from the header dropdown.
- **Behavior:** Configure `Auto-Match on G-code load`, `Require risk confirmation` (Nozzle/Material mismatch gate), purge calculation parameters, and safety reserve grams.
- **Appearance & Language:** Switch between **English / Deutsch**, **Auto / Dark / Light / KobraOrca** themes, and 8 accent schemes.

![Map · Check · Send (Dark Mode)](assets/screenshots/09_map_check_send_darkmode.png)
- **Paths → Resolved Runtime Paths & Automatic Cleanup:**
  - Displays the resolved paths for `Plugin Config`, `Storage Dir`, `Staged G-Code`, `Diagnostics Log`, and **`Backups`**.
  - Old temporary files in `staged_gcode/` are cleaned up automatically during staging and wiped completely when closing OrcaSlicer or reloading the plugin so disk space never fills up.
- **Paths → Backup & Transfer (Export & Import):**
  - Click **`Export Settings (.json)`** (or **`Copy JSON`**) to back up your **printer profiles**, **OrcaSlicer filament `Preset Rules`**, and **behavior/theme settings** into a dated file (`backup.YYYY-MM-DD.json`) saved in your **`Backups`** folder (listed under *Resolved Runtime Paths*).
  - By default, **Moonraker API keys are stripped** for safe sharing (tick *Include Moonraker API keys in export* only for private backups).
  - Click **`Import Settings (.json)`** on another PC or after reinstalling OrcaSlicer to restore all printers and filament rules in one click.

<!-- SCREENSHOT 08: Settings -> Paths tab showing Resolved Runtime Paths (including Backups) and Backup & Transfer card -->
![Settings — Backup & Transfer](assets/screenshots/08_settings_export_import.png)

<a id="live-flush-multiplier-klipper-macro"></a>
### Optional: Live Flush Multiplier During Print (Klipper Macro)
If you notice colors bleeding or wasting too much purge mid-print, you can unlock the live **`Flush: 1.0× ▾`** control in the header (works during an active print without pausing; changes take effect from the next toolchange).

1. Add this macro to **`spoolman_logic.cfg`** *(or to **`ace.cfg`** / **`printer.cfg`** if you don't use Spoolman)* and run **`FIRMWARE_RESTART`** *(you can also copy it directly under **Settings → Behavior → Live Flush Multiplier during print**)*:
   ```ini
   [gcode_macro ACE_SET_PURGE_AMOUNT]
   rename_existing: _ACE_SET_PURGE_AMOUNT_BASE
   variable_live_multiplier: 1.0
   gcode:
     {% set mult = printer["gcode_macro ACE_SET_PURGE_AMOUNT"].live_multiplier|float %}
     {% if 'PURGELENGTH' in params and mult != 1.0 %}
       {action_respond_info("ACE Live Flush: %.2fmm * %.2fx -> %.2fmm" % (params.PURGELENGTH|float, mult, params.PURGELENGTH|float * mult))}
     {% endif %}
     {% set p_len = (" PURGELENGTH=%.2f" % (params.PURGELENGTH|float * mult)) if 'PURGELENGTH' in params else "" %}
     {% set p_spd = (" PURGESPEED=" ~ params.PURGESPEED) if 'PURGESPEED' in params else "" %}
     {% set p_ins = (" INSTANCE=" ~ params.INSTANCE) if 'INSTANCE' in params else "" %}
     _ACE_SET_PURGE_AMOUNT_BASE{p_len}{p_spd}{p_ins}
   ```
2. Check **Settings → Behavior** — once detected, the badge changes to **`✓ Active (1.0×)`** and **`Flush: 1.0× ▾`** appears in the top bar.
3. Click **`Flush: …× ▾`** anytime (including mid-print) to pick a preset or enter a custom multiplier (`0–5.0`). The plugin automatically references your sliced Orca `; flush_multiplier` (e.g. `1.3× (Orca)`) and starting a new print via the plugin resets the Klipper factor back to `1.0`.

---

## 8. FAQ & Troubleshooting

- **`Map · Check · Send` does not open when clicking Print (especially after an OrcaSlicer update):**
  1. Open OrcaSlicer **Plugins** and **disable → re-enable** `Kobra-Van-Kenorca`.
  2. Check **Process → Others → Slicing Pipeline Plugin** and verify `KobraVanKenorca_PostProcess` is listed once.
- **Why didn't `Sync → Orca` change my filament colors in OrcaSlicer?**  
  OrcaSlicer 2.5.x (including 2.5.4) does not yet provide a plugin API to set project slot colors without modifying filament presets. Only the filament presets/profiles are synced; pick colors manually in OrcaSlicer's Filament panel.
- **Need help or reporting a bug?**  
  Open **`⚕ Kobra` → Settings → Diagnostics → Copy Anonymized**. Private LAN IPs, local usernames, and API keys are automatically redacted before copying.
