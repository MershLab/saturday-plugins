# Saturday Official Plugins (`MershLab/saturday-plugins`)

The official plugin marketplace for **Saturday** (`saturday-plugins-official`).

Saturday loads this repository automatically on the Marketplace page (**Connect → Plugins and skills**) and via `saturday plugin`. Every installed plugin stays untrusted until you review its skills, commands, specialist agents, and SHA-256 digest and explicitly click **Trust**.

## Official Catalogue (12 plugins)

| Plugin | Category | Skill | Slash Commands | Specialist Agent |
| --- | --- | --- | --- | --- |
| **PCB Hardware Engineer** (`pcb-hardware-engineer`) | `developer-tools` | `pcb-engineering` | `/pcb-design`, `/pcb-drc`, `/pcb-bom` | `pcb-verifier` |
| **TallyPrime GST Accountant** (`tally-gst-accountant`) | `finance` | `tally-gst` | `/tally-reconcile`, `/gst-check` | `gst-auditor` |
| **Code & Security Reviewer** (`code-reviewer`) | `developer-tools` | `code-review` | `/review-pr`, `/security-audit` | `security-auditor` |
| **Git Release Ops** (`git-release-ops`) | `developer-tools` | `release-ops` | `/release-notes`, `/check-branch` | `release-manager` |
| **VLSI & RTL Verifier** (`vlsi-rtl-verifier`) | `developer-tools` | `rtl-verification` | `/rtl-lint`, `/tb-scaffold` | `rtl-lint-reviewer` |
| **Blender 3D Pipeline** (`blender-3d-artist`) | `utilities` | `blender-pipeline` | `/blender-render`, `/scene-audit` | `blender-td` |
| **Video Post Studio** (`video-post-studio`) | `utilities` | `video-production` | `/video-master`, `/audio-normalize` | `post-engineer` |
| **Contract Redline Counsel** (`contract-redline-counsel`) | `legal` | `contract-review` | `/redline-contract`, `/clause-matrix` | `contract-reviewer` |
| **Healthcare RCM Auditor** (`healthcare-rcm-auditor`) | `finance` | `healthcare-rcm` | `/scrub-claim`, `/denial-triage` | `rcm-scrubber` |
| **Growth Campaign Ops** (`growth-campaign-ops`) | `productivity` | `campaign-ops` | `/campaign-brief`, `/utm-audit` | `growth-analyst` |
| **ROS 2 Robotics Engineer** (`ros2-robotics-engineer`) | `developer-tools` | `ros2-engineering` | `/ros-graph`, `/ros-safety` | `ros2-safety-auditor` |
| **Plugin Starter Template** (`plugin-starter-template`) | `template` | `plugin-authoring` | `/new-plugin` | `plugin-reviewer` |

## Installing from Saturday

- **Desktop UI:** Open **Connect → Plugins and skills → Public**, click **Install**, then **Review & Trust**.
- **CLI:**
  ```sh
  saturday plugin market add MershLab/saturday-plugins
  saturday plugin install pcb-hardware-engineer
  saturday plugin trust pcb-hardware-engineer
  ```

## Quality & Security Standards

Every plugin in this repository is validated by `scripts/validate.py` and CI:
- Valid `.claude-plugin/plugin.json` matching `marketplace.json` version and slug
- Practitioner-grade `skills/*/SKILL.md` with YAML frontmatter, pre-flight checklists, and verification gates
- Structured `commands/*.md` slash commands and dedicated `agents/*.md` specialist definitions
- Local 64×64 RGBA PNG icons under `assets/<slug>/icon.png` (SVG icons are intentionally disallowed)
- Zero hidden instructions or prompt-injection findings under Saturday's trust scanner

## License

Apache-2.0 — see [LICENSE](LICENSE).
