<p align="center">
  <img src="assets/kobra_orca_logo.png" alt="Kobra-Van-Kenorca Logo" width="420" />
</p>

# Kobra-Van-Kenorca (`⚕ Kobra`)

**Vanilla / Tunneled Klipper & ACE Pro Bridge for OrcaSlicer**

> **Compatibility Notice:** This plugin **only works with Vanilla Klipper or Tunneled Vanilla Klipper** (via Moonraker) and is **not compatible with stock Anycubic firmware / Rinkhals** unless running a Vanilla/Tunneled Klipper setup. Designed for **Kobra S1, Kobra S1 Max, Kobra 3, and Kobra 3 Max** ACE Pro configs (Kobra X / Kobra 2 Pro are not supported). So far, it has **only been tested on an Anycubic Kobra S1**.

Kobra-Van-Kenorca (OrcaSlicer tab: **`⚕ Kobra`**) integrates supported Anycubic Kobra printers running **Vanilla Klipper** (or **Tunneled Vanilla Klipper**) and **ACE Pro** (1–4 units, slots `T0`–`T15`) into **OrcaSlicer 2.5.0+**. Built exclusively on the Python standard library, it runs inside OrcaSlicer's embedded CPython runtime with zero external dependencies.

- **Full Step-by-Step Guide (with Screenshots):** [USER_GUIDE.md](USER_GUIDE.md)
- **Release History:** [CHANGELOG.md](CHANGELOG.md)

---

## Features

- **Hybrid Print-Intercept & Instant Loading UX:** Works both via the blocking **`WINDOW_MODAL` Print-Intercept** when clicking **Print** in Preview (enabled via **Process → Others → Slicing Pipeline Plugin** as `KobraVanKenorca_PostProcess`) and directly via the **`⚕ Kobra` tab**. Shows an instant **Calculating… → Sending…** progress overlay so large G-codes never feel frozen.
- **Map · Check · Send Pre-Print Dialog:** Map Slicer extruders to physical ACE Pro slots (`T0`–`T15`, 1–4 ACE units), share one slot across multiple extruders, preview mapped colors live on the embedded thumbnail, review unified **Nozzle Size & Material Mismatch** warnings, or export patched files via `Export .gcode...`.
- **`Sync → Orca` & `Preset Rules`:** Sync non-empty ACE Pro slots (`T0`–`T15`) into OrcaSlicer's project filament slots using a 3-tier priority cascade: Spoolman `orca_preset` → searchable **Preset Rules** → compatible Generic material default.
- **Reversible G-Code Post-Processing & `ACE_CHECK_PRINT_TOOLS` Support:**
  - Computes `ACE_SET_PURGE_AMOUNT PURGELENGTH=<mm>` from `; flush_multiplier`, `; flush_volumes_matrix`, `; flush_volumes_vector`, and `; filament_diameter` using the original Slicer tool indices before remapping `T<n>`, `G9111 tool=<n>`, and OrcaSlicer's `; filament used [mm]` summary (preventing false `ACE_CHECK_PRINT_TOOLS` aborts when remapping e.g. `T5` or `T8` to `T2` / `T7`).
  - Pre-print toggles for **Skip Purge** (`SKIP_PURGE_FOR_ALREADY_LOADED_TOOL=1`, K3/K3M `G9111`; KS1/KS1M `G9111` handles smart skip natively) and **Unload after print** (`PRINT_END CUT_TIP=1` or fallback `CUT_TIP`).
- **Live Flush Multiplier (`Flush: …× ▾`, Mid-Print Adjustable):** Always visible in the header when online (with a built-in setup hint if not yet configured). With the optional `[gcode_macro ACE_SET_PURGE_AMOUNT]` wrapper in `spoolman_logic.cfg` (or `ace.cfg` / `printer.cfg` without Spoolman; see [USER_GUIDE.md](USER_GUIDE.md#live-flush-multiplier-klipper-macro)), adjust purge scaling (`0–5.0`, referenced to your sliced Orca `; flush_multiplier`) live **mid-print without pausing** — effective from the next toolchange and automatically reset on new prints.
- **Flush & Audit Dashboard:** Inspect the flush vector, N×N flush heatmap, and every toolchange event.
- **Pre-Print Filament Remaining Prediction:** Estimates print + purge + startup `G9111` usage per mapped slot against Spoolman remaining weight and warns on low safety reserve or insufficient filament.
- **Spoolman Integration & Klipper `spoolman_logic.cfg` Manager:**
  - Resolves numeric spool IDs, manufacturer SKUs, and Klipper `save_variables.sku_map` entries (`MAP_SKU` via [`spoolman_logic.cfg`](https://github.com/Kobra-S1/ACEPRO/tree/dev/config)), with searchable colored spool pickers, `last_used` ranking, and `SKU:` labels.
  - Built-in **Spoolman:** bar with active spool badge, searchable **Change Spool** (`SET_ACTIVE_SPOOL`), **Eject Spool** (`CLEAR_ACTIVE_SPOOL`), non-modal **Open Spool Manager** window, **SKU & Slot Manager** (`MAP_SKU` / `UNMAP_SKU` / `SPOOLMAN_MANUAL_SLOT` with **Edit Slot** shortcut and automatic `ACE_SET_SLOT` color/material/temp sync for non-RFID spools), and live **Setup Health Check**.
- **Endless Spool Control & Backup Chain Prediction:**
  - Clickable **`Endless Spool: Off / Exact / Material / Next Slot ▾`** dropdown directly in the top status bar (works anytime, including mid-print) and live `∞ Backup` indicator in the Slot Bay.
  - Pre-print **Endless Spool** toggle & match-mode selector inside `Map · Check · Send` (applied to Klipper only on Upload / Print) with green `↻ Backup: T<n>` badges and deficit coverage checks.
- **ACE Pro Live Control, Manual Slot Editor, External Spool & Dryer:**
  - Per-slot **Load**, **Unload**, **Full Unload** (with tangle warning), **Auto-Feed**, and **Edit (`✎`)** (`ACE_SET_SLOT` color picker, material, temp, or **Mark Empty**) for non-RFID spools.
  - **Live ACE Power (`⏻`) & External Spool Bar:** Toggle `output_pin ACE_Pro`; when OFF, `Map · Check · Send` supports External Spool mode and the main tab reveals **Load / Unload / Extrude +50mm / Cut Tip / Cooldown** controls.
  - Multi-unit **ACE Dryer** control (presets & custom temp, per-unit `ACE Temp` & `Humidity`) with automatic post-command status refresh.
- **Multi-Printer Profiles, Backup & Transfer, Safety & Themes:**
  - Switch printer profiles from the header, export/import printers, `Preset Rules`, and behavior settings as `backup.YYYY-MM-DD.json`, and enjoy automatic `staged_gcode/` cleanup on exit/reload.
  - Locks hardware actions during active prints (with **Unlock / Lock** override), supports **EN / DE**, **Auto / Dark / Light / KobraOrca** themes, 8 accent palettes, and anonymized diagnostics export.

---

## Requirements

- **OrcaSlicer:** `2.5.0` or newer (Python plugin API enabled).
- **Printer & Firmware:** Anycubic Kobra S1 / KS1M / K3 / K3M with Vanilla Klipper (or Tunneled Vanilla Klipper), Moonraker, and ACE Pro driver/macros.
- **Required Klipper Macros & Moonraker Objects:**
  - Moonraker objects: `ace` / `ace_state` / `ace_instance_0..3` / `save_variables`, `print_stats`.
  - Klipper macros: `ACE_SET_PURGE_AMOUNT`, `ACE_CHANGE_TOOL`, `ACE_SMART_UNLOAD`, `ACE_FULL_UNLOAD`, `ACE_ENABLE_FEED_ASSIST`, `ACE_DISABLE_FEED_ASSIST`, `ACE_START_DRYING`, `ACE_STOP_DRYING`, `G9111`, `PRINT_END` (supporting `CUT_TIP`), `CUT_TIP`.
- **Optional:** Spoolman server (`/api/v1/spool` v1 REST API) + [`spoolman_logic.cfg`](https://github.com/Kobra-S1/ACEPRO/tree/dev/config) included in `printer.cfg` (`[include spoolman_logic.cfg]`) and `[spoolman]` configured in `moonraker.conf` (see [USER_GUIDE.md](USER_GUIDE.md#3-spoolman-setup--slot--sku-mapping-spoolman_logiccfg) for `MAP_SKU` & mapping instructions).

---
## Installation

1. Open **OrcaSlicer**.
2. Click the **Hamburger Menu** (top left).
3. Click the **dropdown arrow** next to **Install plugin** and switch it to **Install local plugin**.
4. Click it, select `kobra_van_kenorca_plugin.py`, and load it.
5. Check the **Activate** checkbox — done!

![OrcaSlicer Local Plugin Installation](https://github.com/Gwebster-r/Kobra-Van-Kenorca/blob/dev/assets/screenshots/12_Orca_install_Plugin_instructuion.png?raw=true)

> **Upgrading:**  
> Simply replace the existing `.py` file with the new version, then right-click the plugin in the OrcaSlicer Plugin menu and click **Reload**.  
> *(Migrating from `KobraOrca`, `vKobraACE`, or `kobra_s1_ace_plugin`? Remove the old `.py` file if present — your saved settings, printer profiles, and slicing pipeline entry migrate automatically into `Kobra-Van-Kenorca`.)*

### Uninstallation

* **Via UI:** In the OrcaSlicer Plugin menu, right-click the plugin and select **Delete**.
* **Manually:** Remove `kobra_van_kenorca_plugin.py` (and optionally its plugin storage folder inside OrcaSlicer's `orca_plugins` data directory), then restart OrcaSlicer.

---

## Permissions & Privacy


On startup (and when configuring URLs in **Settings → Connection**), OrcaSlicer prompts for:

- **`fs_read`:** Narrow read-only access to OrcaSlicer's temporary model directory (`orcaslicer_model/*`) for automatic post-slice G-code capture.
- **`network_http`:** Access strictly to your configured Moonraker and (optional) Spoolman URLs.
- **`threading`:** Background worker threads so HTTP requests and G-code analysis never freeze the UI.

Diagnostic summaries copied from **Settings → Diagnostics** automatically redact private LAN IPv4 addresses, local home directory usernames, URL credentials, and API keys.

---

## Offline Usage

G-code header/flush analysis, local `.gcode` / `.gcode.3mf` loading (*Browse .gcode*), color mapping, and local patching (*Apply & Patch Locally*) work completely offline without Moonraker or Spoolman.

Standalone CLI usage is also supported:

```bash
python3 kobra_van_kenorca_plugin.py <gcode_file> --tool-map 0:0,1:1
```

## OrcaSlicer 2.5.0 Permissions

- **Filesystem (`fs_read` / `fs_write`):** On first use, OrcaSlicer may ask once to allow read-only access (`fs_read`) to OrcaSlicer's temporary `orcaslicer_model/*` preview G-code folder and static state-file writes (`state.json` / `state.json.tmp` inside plugin storage or the `Kobra-Van-Kenorca` user backup folder).
- **Network (`network_http`):** When configuring Moonraker or Spoolman, approve the base host entry (e.g. `http://<printer-host>`) once so all Moonraker/Spoolman endpoints work without per-endpoint prompts.
