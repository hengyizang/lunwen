---
license: other
pretty_name: EmbodiVerse-100 Task Environments
tags:
  - robotics
  - embodied-ai
  - simulation
  - isaac-sim
  - newton
---

# EmbodiVerse-100 Task Environments

Official open-source simulation task packages (**`EmbodiVerse-100`**, `L1` base condition) for **[EmbodiVerse](https://github.com/MirroS-Lab/EmbodiVerse)** (`embodiverse-client` SDK).

**EmbodiVerse** spans **143 open-world robot embodiments** across **5 application domains** (*Engineering*, *Transport*, *Services*, *Agriculture*, and *Science*) and three nested benchmark tiers (**EmbodiVerse-1K**, **EmbodiVerse-500**, and **EmbodiVerse-100**). Here we release **100 `L1` tasks across 100 distinct embodiments (`114.1 GiB` total)** for local interactive testing, closed-loop agent development, and self-evaluation on your own Linux RTX GPU. For full **EmbodiVerse-500** (`L1`–`L3`) evaluation and official Leaderboard inclusion, please contact us via **[Official Evaluation & Community](https://github.com/MirroS-Lab/EmbodiVerse#-official-evaluation--community)** (`embodiverse@mirros.ai`).

## Versioning & Reproducibility

This dataset uses **immutable Git tags** (`v1.0.0`, `v1.0.1`, ...) together with per-task version metadata (`task_version`, `core_version`, and `sha256`) in `manifest.json` and release notes in `CHANGELOG.md`:

- **Pin a specific release for reproducible evaluation**:
  ```bash
  hf download MirroS-Lab/EmbodiVerse --repo-type dataset --revision v1.0.0 --local-dir ./task_env
  ```
- **Upgrade to the latest fixes on `main`**: re-download updated files into `./task_env` and re-run `sudo python3 ./task_env/tooling/install_local.py` (the installer checks SHA-256 digests and only updates changed files).
- **Patch releases (`v1.0.x`)** contain runtime/packaging/compatibility fixes that preserve physics dynamics and evaluation criteria (`breaking_eval: false`). **Minor releases (`v1.x.0`)** record any task physics or criteria changes per task in `manifest.json` and `CHANGELOG.md`.

## Package Layout

- `embodiverse-core.tar.gz` — Shared simulation runtime bridge, pinned dependency lockfiles (`Isaac Sim 5.1` + `Newton` + optional `Blender 5.2.3 LTS` installer), and local task control tools (`tooling/`).
- `tasks/<TaskID>.tar.gz` — Self-contained 3D USD scenes, robot models, and step-level verifiers for each `EmbodiVerse-100` task (`E001-T201` .. `E138-T201`). Download all 100 tasks (requires `>= 150 GB` free disk space) or pass specific task shards.
- `manifest.json` & `SHA256SUMS` — Release metadata and SHA-256 integrity digests.

## Quick Setup (Ubuntu 22.04+ x86_64 · NVIDIA RTX GPU)

Run from inside your `embodiverse-client` repository checkout (`conda create -n embodiverse python=3.12 -y && conda activate embodiverse && pip install . huggingface_hub`):

```bash
# 1. Download core + all 100 task shards into ./task_env (or append specific files to download 1 starter task)
hf download MirroS-Lab/EmbodiVerse --repo-type dataset --local-dir ./task_env
tar -xzf ./task_env/embodiverse-core.tar.gz -C ./task_env

# 2. Install Isaac Sim + Newton + Blender 5.2.3 LTS (or run `sudo bash ./task_env/tooling/install_runtime.sh`)
pip install uv==0.13.0
uv pip install --python "$CONDA_PREFIX/bin/python" \
  --default-index https://pypi.org/simple --index https://pypi.nvidia.com \
  --index-strategy unsafe-best-match -r ./task_env/requirements/task-runtime.txt
sudo bash ./task_env/tooling/install_blender.sh

# 3. Register task shards & start local service (auto-detects Conda env & creates ~/.embodiverse/connection.json)
sudo python3 ./task_env/tooling/install_local.py

# 4. Launch any installed task via CLI (or run `python ./task_env/tooling/console.py --port 8878` for browser UI)
python ./task_env/tooling/ev_client.py start --task E001-T201

# 5. Run closed-loop demo and save camera frames + rollout.mp4 video
python examples/minimal_example.py --steps 15 --fps 5 --out ./gpu_eval_out

# 6. Switch to another task or stop when finished
python ./task_env/tooling/ev_client.py start --task E086-T301
python ./task_env/tooling/ev_client.py stop
```

## Included Task Shards — EmbodiVerse-100 (100)

| Task ID | Domain | Embodiment | Task | Archive Size |
| :--- | :--- | :--- | :--- | :--- |
| `E001-T201` | Transport | `E001` · Franka Panda | Scan Parcel Label | `320.5 MiB` |
| `E002-T301` | Services | `E002` · Franka Panda Cobot Pump | Retrieve Shelf Product | `554.9 MiB` |
| `E003-T302` | Services | `E003` · Marvin Sharpa | Sweep Glass Fragments | `397.7 MiB` |
| `E004-T302` | Services | `E004` · UR5e Shadow Hand | Draw Vertical Line | `222.6 MiB` |
| `E005-T302` | Services | `E005` · X Arm7 Aero Hand | Pour Water | `67.9 MiB` |
| `E006-T301` | Services | `E006` · KUKA Iiwa7 LEAP Hand | Tighten Light Bulb | `177.4 MiB` |
| `E007-T401` | Agriculture | `E007` · Franka Panda Allegro V5 | Spray Plant Leaves | `164.2 MiB` |
| `E008-T103` | Engineering | `E008` · Sphinx Hand | Insert D Peg | `54.0 MiB` |
| `E010-T104` | Engineering | `E010` · X Arm7 HASHI | Insert Peg | `64.7 MiB` |
| `E012-T102` | Engineering | `E012` · Franka Panda Spi Robs | Grasp Sleeve Behind Pipe | `1583.9 MiB` |
| `E013-T302` | Services | `E013` · Rainbow RBY1 A | Load Dishwasher | `975.5 MiB` |
| `E014-T302` | Services | `E014` · ARXA Cone | Load Oven | `587.4 MiB` |
| `E015-T305` | Services | `E015` · Dual Arm Mobile Manipulator | Organize Desk Drawer | `292.1 MiB` |
| `E016-T301` | Services | `E016` · Hello Robot Stretch4 | Deliver Remote To Bedside Tray | `576.0 MiB` |
| `E017-T101` | Engineering | `E017` · Unitree B1 Z1 | Turn Valve Handwheel | `318.6 MiB` |
| `E018-T103` | Engineering | `E018` · Spot Arm | Retrieve Wrench | `750.1 MiB` |
| `E019-T301` | Services | `E019` · Microduck | Kick Ball Into Goal | `138.9 MiB` |
| `E020-T102` | Engineering | `E020` · Phantom X Hexapod | Cross Drainage Channel | `63.6 MiB` |
| `E021-T302` | Services | `E021` · Unitree G1 Dex3 | Load Dishwasher | `1339.3 MiB` |
| `E022-T201` | Transport | `E022` · Unitree H2 Inspire | Lift Crate | `744.4 MiB` |
| `E024-T101` | Engineering | `E024` · Drill Pipe Handling System | Stage Pup Joint | `1174.7 MiB` |
| `E025-T202` | Transport | `E025` · ABBIRB6700 | Sort Steel Billets | `671.5 MiB` |
| `E026-T105` | Engineering | `E026` · Juki AMS221 F | Sew S Curved Seam | `265.4 MiB` |
| `E029-T102` | Engineering | `E029` · Haas DT1 | Countersink Hole | `388.4 MiB` |
| `E030-T101` | Engineering | `E030` · Schmidt Servo Press616 | Press Fit Bearing | `54.4 MiB` |
| `E031-T204` | Transport | `E031` · Counterbalance Forklift | Deliver Pallet To Platform | `582.4 MiB` |
| `E032-T203` | Transport | `E032` · Kr AZ64431 | Turn And Park Semitrailer | `1199.9 MiB` |
| `E033-T201` | Transport | `E033` · Vanderlande Bagload | Feed Baggage To Scanner | `156.6 MiB` |
| `E034-T202` | Transport | `E034` · Towbarless Aircraft Tractor | Push Back Aircraft | `229.8 MiB` |
| `E035-T202` | Transport | `E035` · Toyota RRE160 H | Retrieve Blocked Rack Pallet | `421.9 MiB` |
| `E036-T202` | Transport | `E036` · Toyota Turret Forklift | Rearrange Rack Pallets | `102.3 MiB` |
| `E037-T203` | Transport | `E037` · Combilift C4000 E | Exchange Clamp And Store Panel | `33.4 MiB` |
| `E038-T201` | Transport | `E038` · Manitou Telehandler | Deliver Pallet Across Barrier | `324.7 MiB` |
| `E039-T201` | Transport | `E039` · Automated Parking System | Store And Retrieve Cars | `750.7 MiB` |
| `E040-T201` | Transport | `E040` · Mecalux SCX | Retrieve Warehouse Pallet | `30.1 MiB` |
| `E041-T202` | Transport | `E041` · Branching Conveyor System | Clear Conveyor Jam | `1046.1 MiB` |
| `E043-T202` | Transport | `E043` · Ship To Shore Crane | Load Ship Container | `1135.1 MiB` |
| `E044-T202` | Transport | `E044` · Overhead Bridge Crane | Load Steel Plate | `488.0 MiB` |
| `E045-T202` | Transport | `E045` · Harbor Slewing Crane | Unload Bulk Cargo | `1345.5 MiB` |
| `E046-T102` | Engineering | `E046` · Gantry Crane | Dose Concrete Into Mold | `558.0 MiB` |
| `E047-T202` | Transport | `E047` · Tower Crane | Deliver Basket Around Building | `2703.7 MiB` |
| `E048-T101` | Engineering | `E048` · Truck Mounted Crane | Place Rooftop HVAC Unit | `2107.1 MiB` |
| `E049-T101` | Engineering | `E049` · VMTCET200 | Load Stone Pile | `1389.9 MiB` |
| `E050-T301` | Services | `E050` · Wheeled Demolition Robot | Sort Demolition Debris | `1484.8 MiB` |
| `E051-T104` | Engineering | `E051` · Wheeled Breaker Carrier | Clear Debris With Blade | `2479.2 MiB` |
| `E053-T201` | Transport | `E053` · Single Drum Road Roller | Board Transport Trailer | `4188.8 MiB` |
| `E054-T201` | Transport | `E054` · Dump Truck | Deliver Aggregate To Bays | `5708.8 MiB` |
| `E058-T101` | Engineering | `E058` · Vogele Super1800 Dash5 X | Pave Along Curb | `2360.5 MiB` |
| `E059-T105` | Engineering | `E059` · Falcon100 | Relocate Traffic Cones | `494.2 MiB` |
| `E060-T102` | Engineering | `E060` · Built Robotics RPD35 | Drive Piles With Refusal Detection | `4850.2 MiB` |
| `E061-T101` | Engineering | `E061` · Built Robotics RPS25 | Guide Pile Through Stabilizer | `2074.1 MiB` |
| `E062-T102` | Engineering | `E062` · FBR Hadrian X | Lay Reinforced Masonry Courses | `1655.8 MiB` |
| `E063-T102` | Engineering | `E063` · Hilti Jaibot | Drill Anchors Through Deck Openings | `3822.2 MiB` |
| `E064-T101` | Engineering | `E064` · AES Maximo | Place Solar Modules | `1682.8 MiB` |
| `E065-T102` | Engineering | `E065` · Okibo EG6 | Remove Paint From Veneer | `1981.2 MiB` |
| `E066-T201` | Transport | `E066` · Smartlift SL608 HLE | Return Glass To Rack | `9514.1 MiB` |
| `E067-T101` | Engineering | `E067` · Sandvik DS412i | Install Roof Bolt | `95.9 MiB` |
| `E069-T101` | Engineering | `E069` · Westinghouse Pegasys | Inspect Steam Generator Tubes | `840.1 MiB` |
| `E074-T301` | Services | `E074` · Heil Sentien ASL | Empty Waste Bin | `1362.8 MiB` |
| `E075-T103` | Engineering | `E075` · Winch Snow Groomer | Set Ski Tracks | `162.8 MiB` |
| `E076-T101` | Engineering | `E076` · X Human Lingkong K3 | Clean Facade Glass | `97.6 MiB` |
| `E078-T404` | Agriculture | `E078` · Forestry Forwarder | Collect Scattered Logs | `782.1 MiB` |
| `E079-T401` | Agriculture | `E079` · Ponsse Scorpion King H7 | Fell Tree | `7740.0 MiB` |
| `E080-T401` | Agriculture | `E080` · Woody1 Tree Climbing Pruner | Prune Selected Branch | `683.0 MiB` |
| `E083-T401` | Agriculture | `E083` · Ripe Robotics Eve Mk5 | Harvest Apples | `2653.9 MiB` |
| `E084-T402` | Agriculture | `E084` · DFKI Shivaa | Harvest Blueberry | `1482.3 MiB` |
| `E086-T301` | Services | `E086` · Mammotion Yuka Sweeper | Collect Fallen Leaves | `118.3 MiB` |
| `E087-T305` | Services | `E087` · DVRK Dual PSM | Transfer Needle Between Arms | `1118.3 MiB` |
| `E089-T301` | Services | `E089` · Aescape Massage System | Massage Back | `1770.3 MiB` |
| `E090-T302` | Services | `E090` · Toyota HSRB | Deliver Medicine Carton | `146.0 MiB` |
| `E091-T302` | Services | `E091` · ADA Wheelchair | Retrieve Flashlight From Drawer | `320.4 MiB` |
| `E092-T302` | Services | `E092` · Wall E | Sort Litter | `3091.7 MiB` |
| `E093-T102` | Engineering | `E093` · Nordic Dino WB Electric | Clean Wing Leading Edge | `1308.0 MiB` |
| `E094-T301` | Services | `E094` · Saros Z70 Inspired | Clear Cup And Clean Spill | `365.0 MiB` |
| `E096-T304` | Services | `E096` · Karcher CW3 | Wash Wheel Rims | `300.9 MiB` |
| `E097-T304` | Services | `E097` · Magirus M32 L | Position Basket Above Obstacles | `2416.4 MiB` |
| `E098-T302` | Services | `E098` · Rosenbauer Panther6x6 Stinger54 | Extinguish Aircraft Engine Fire | `1001.8 MiB` |
| `E099-T304` | Services | `E099` · Shark Colossus | Ventilate Building | `737.8 MiB` |
| `E102-T303` | Services | `E102` · Teodor EVO | Recover Vehicle Battery | `899.2 MiB` |
| `E103-T101` | Engineering | `E103` · Canadarm2 Dextre | Replace Equipment Module | `1181.9 MiB` |
| `E106-T201` | Transport | `E106` · Astrobee Three Finger | Perch On Handrail | `94.8 MiB` |
| `E107-T102` | Engineering | `E107` · Lunar Excavator | Collect Regolith Mobile | `689.4 MiB` |
| `E112-T102` | Engineering | `E112` · NASAARMADAS | Install Solar Module | `1896.4 MiB` |
| `E113-T505` | Science | `E113` · Apollo Lunar Module | Land In Facility Environment | `164.9 MiB` |
| `E120-T104` | Engineering | `E120` · Seaeye Falcon HLK43000 | Open And Prop Intake Grating | `761.1 MiB` |
| `E121-T302` | Services | `E121` · Clearbot Class3 | Clear Collection Intake | `3301.4 MiB` |
| `E123-T101` | Engineering | `E123` · Erickson S64 E Air Crane | Install Tower Section | `2015.2 MiB` |
| `E124-T201` | Transport | `E124` · M600 Spi Robs | Deliver Parts Bucket | `531.7 MiB` |
| `E125-T201` | Transport | `E125` · M600 Sling | Transport Sling Load | `3138.6 MiB` |
| `E127-T101` | Engineering | `E127` · UMI On Air | Install And Activate Lamp | `505.8 MiB` |
| `E128-T103` | Engineering | `E128` · FA Hexa Viper X300 Vacuum | Apply Adhesive Patch | `988.8 MiB` |
| `E129-T201` | Transport | `E129` · M4 Morphobot | Deliver Cargo Across Trench | `213.1 MiB` |
| `E131-T103` | Engineering | `E131` · CMUHEBI Snake | Climb Pole By Wrapping | `78.3 MiB` |
| `E132-T102` | Engineering | `E132` · Olympus Jumping Robot | Jump Onto Platform | `1011.2 MiB` |
| `E133-T203` | Transport | `E133` · Tesla Roadster Thruster Concept | Park Car Parallel To Curb | `1046.5 MiB` |
| `E134-T101` | Engineering | `E134` · Doc Ock | Inspect Bridge Coating | `144.5 MiB` |
| `E135-T101` | Engineering | `E135` · Array Bot | Align Bar | `26.6 MiB` |
| `E136-T201` | Transport | `E136` · Handroid | Push Carton | `284.0 MiB` |
| `E137-T101` | Engineering | `E137` · Detachable Crawling Hand | Collect Fasteners | `203.4 MiB` |
| `E138-T201` | Transport | `E138` · Modular Foldable Surface | Transfer Carton | `217.4 MiB` |
