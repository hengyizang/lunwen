# EmbodiVerse-100 Release Changelog

## v1.0.0 (2026-12-02)

Initial full public release of **EmbodiVerse-100** (`100` `L1` tasks across `100` embodiments).

- **Core (`core_version: 1.0.0`)**:
  - Shared runtime bridge, pinned Isaac Sim 5.1 + Newton + Blender 5.2.3 LTS requirements, and local Harbor service tooling.
  - Prebuilt coupler filter library fallback for hosts without a system C compiler (`E024-T101`).
  - Cross-GPU architecture Warp kernel cache handling (including RTX 5090 D `sm_120`), container cgroup fallback, frozen L1 default seed preservation (`E065-T102`), and 64 GiB host memory ceiling adjustment (`E038-T201`).
- **Task Shards (`100/100`, `task_version: 1.0.0`, `breaking_eval: false`)**:
  - Complete 100/100 `EmbodiVerse-100` `L1` shards (`E001-T201` .. `E138-T201`), including `E054-T201`, `E066-T201`, and `E079-T401`.
  - All USD/URDF/MJCF/material references relativized with zero host-local absolute paths and full SHA-256 integrity verification (`SHA256SUMS`).
