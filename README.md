# EMTP Native Automation — v0.1

Portable Agent Skill for locally installed Windows EMTPWorks/EMTP. No MCP required. The instructions are in English for coding agents; user setup is below in Indonesian. This is a starter kit, not a fully connected or tested EMTP integration.

## Instalasi

Ekstrak ZIP sehingga folder `emtp-native-automation` berisi `SKILL.md` langsung. Salin folder tersebut ke salah satu lokasi project:

- Antigravity: `<project>/.agents/skills/emtp-native-automation/` (versi yang memakai `.agent/skills` juga dapat menggunakan lokasi lama).
- Codex: `<project>/.agents/skills/emtp-native-automation/`.
- Claude Code: `<project>/.claude/skills/emtp-native-automation/`.

Buka project di agent lokal Windows dengan akses terminal dan izin file yang diperlukan. Muat ulang sesi jika skill belum terdeteksi. Python 3 diperlukan untuk helper discovery dan validasi CSV, tetapi Python runtime EMTP harus mengikuti versi yang didukung vendor. Tidak ada dependency pip untuk helper ini.

Prompt pertama:

> Use the emtp-native-automation skill. Discover my installed EMTPWorks version and native scripting interfaces. Inspect the local documentation and examples. Build and test a minimal RLC transient case on a working copy. Prioritize verified native Python; use EMTPWorks JavaScript if necessary. Do not use MCP. Report verified capabilities, exact commands and evidence. If native script launch requires manual interaction, provide the script and exact steps rather than claiming it ran.

Prompt lanjutan (setelah qualification):

> Use emtp-native-automation to create a separate working copy of my EMTP model, inspect its topology and device parameters, run a baseline and fault resistance sweep, export currents and voltages, and verify convergence. Ask only for missing material electrical inputs.

## Catatan status

Helper Python diuji secara offline melalui fixture sintetis dan direktori tiruan. Probe JavaScript didasarkan pada documented host calls, belum dijalankan pada EMTPWorks. Tidak ada instalasi atau lisensi EMTPWorks dalam lingkungan pembuatan paket ini. Import Python API, engine command dan perangkat library sengaja tidak di-hardcode karena bergantung pada instalasi lokal. Agent harus menjalankan qualification terlebih dahulu.

Referensi vendor: `references/native-interfaces.md`. Petunjuk format dan lokasi skill: https://antigravity.google/docs/skills ; https://developers.openai.com/api/reference/cli ; https://code.claude.com/docs/en/skills .
