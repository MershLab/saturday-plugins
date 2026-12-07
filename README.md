# Saturday Official Plugins (`MershLab/saturday-plugins`)

The official plugin marketplace for **Saturday** (`saturday-plugins-official`).

Saturday loads this repository automatically on the Marketplace page (**Connect → Plugins and skills**) and via `saturday plugin`. Every installed plugin stays untrusted until you review its skills, commands, and digest and explicitly click **Trust**.

## Catalogue (12 plugins)

| Plugin | Category | Description |
| --- | --- | --- |
| **PCB Hardware Engineer** (`pcb-hardware-engineer`) | `developer-tools` | End-to-end PCB layout, native 2-layer routing, DRC/ERC verification, Gerber/Excellon export, and JLCPCB BOM/CPL readiness. |
| **TallyPrime GST Accountant** (`tally-gst-accountant`) | `finance` | TallyPrime XML ledger indexing, Indian GSTIN/CGST/SGST/IGST pre-flight checks, balanced batch vouchers, and bank statement drafting. |
| **Code & Security Reviewer** (`code-reviewer`) | `developer-tools` | Defect-first pull request reviews, test falsification checks, fail-closed boundary audits, and OWASP security triage. |
| **Git Release Ops** (`git-release-ops`) | `developer-tools` | Clean branch hygiene, semantic changelog drafting from real git history, tag verification, and pre-release checklists. |
| **VLSI & RTL Verifier** (`vlsi-rtl-verifier`) | `developer-tools` | SystemVerilog and Verilog RTL lint, clock-domain crossing checks, reset-polarity audits, and testbench scaffolding. |
| **Blender 3D Pipeline** (`blender-3d-artist`) | `utilities` | Headless Blender Python scene scripting, render pre-flight validation, camera/lighting checks, and asset export. |
| **Video Post Studio** (`video-post-studio`) | `utilities` | FFmpeg/FFprobe video mastering, loudness normalization (-14/-16 LUFS), stream inspection, and delivery transcoding. |
| **Contract Redline Counsel** (`contract-redline-counsel`) | `legal` | Structured commercial contract review, clause risk matrices, liability/indemnity checks, and clean redline drafting. |
| **Healthcare RCM Auditor** (`healthcare-rcm-auditor`) | `finance` | Medical claim scrubbing, ICD-10/CPT pairing sanity checks, denial-code triage, and clean EDI 837/835 summaries. |
| **Growth Campaign Ops** (`growth-campaign-ops`) | `productivity` | UTM taxonomy auditing, launch brief checklists, funnel conversion diagnostics, and A/B test sample-size checks. |
| **ROS 2 Robotics Engineer** (`ros2-robotics-engineer`) | `developer-tools` | ROS 2 node/topic graph inspection, QoS compatibility audits, launch file checks, and actuation safety gates. |
| **Plugin Starter Template** (`plugin-starter-template`) | `template` | Official scaffold and reference guide for authoring clean, trust-verified Saturday plugins with skills, commands, and icons. |

## Installing from Saturday

- **Desktop UI:** Open **Connect → Plugins and skills**, browse or search, click **Install**, then **Review & Trust**.
- **CLI:**
  ```sh
  saturday plugin market add MershLab/saturday-plugins
  saturday plugin install pcb-hardware-engineer
  saturday plugin trust pcb-hardware-engineer
  ```

## Contributing a Plugin

1. Copy `plugins/plugin-starter-template` to `plugins/<your-plugin-slug>`.
2. Add your `.claude-plugin/plugin.json`, `skills/<skill>/SKILL.md`, optional `commands/*.md`, and a 64×64 PNG icon at `assets/<your-plugin-slug>/icon.png`.
3. Register your entry in `marketplace.json` and run:
   ```sh
   python scripts/validate.py
   ```
4. Open a pull request against `main`.

## License

Apache-2.0 — see [LICENSE](LICENSE).
