# THUD++: A Large-Scale Dynamic Indoor Scene Dataset for Mobile Robots

THUD++ is a large-scale dynamic indoor scene dataset designed for mobile robot research. It provides multi-modal RGB-D data, pedestrian trajectories, and a navigation emulator for benchmarking perception and navigation algorithms.

## 🧭 Overview

THUD++ consists of three main components:

1. **RGB-D Dataset**
2. **Trajectory Dataset**
3. **Emulator**

---

### 1. RGB-D Dataset

Due to the size of the full dataset, only a demo subset of the RGB-D data is hosted on Zenodo.  
The **full dataset** can be downloaded from: [`Google Drive`](https://drive.google.com/file/d/1x9O3BBTiCS5F0MQUFz-MNPWb-5nDXnTs/view?pli=1)

The RGB-D dataset contains **8 real scenes** and **5 synthetic scenes**. To make it easy to use, all scenes share a unified directory structure. Most scenes follow the structure illustrated below.

#### 1.1 Dataset Directory Structure (Example)

```text
RGB-D
├── Real_Scenes
│   └── Store
│       ├── static
│       │   ├── Capture_1
│       │   │   ├── Camera_intrinsics
│       │   │   │   └── camera-intrinsics.txt
│       │   │   ├── Depth
│       │   │   │   ├── frame-000000.depth.png
│       │   │   │   ├── frame-000001.depth.png
│       │   │   │   └── ...
│       │   │   ├── Label
│       │   │   │   ├── 2D_Object_Detection
│       │   │   │   │   ├── frame-000000.json
│       │   │   │   │   ├── frame-000001.json
│       │   │   │   │   └── ...
│       │   │   │   ├── 3D_Object_Detection
│       │   │   │   │   ├── frame-000000.txt
│       │   │   │   │   ├── frame-000001.txt
│       │   │   │   │   └── ...
│       │   │   │   ├── Pose
│       │   │   │   │   ├── frame-000000.pose.txt
│       │   │   │   │   ├── frame-000001.pose.txt
│       │   │   │   │   └── ...
│       │   │   │   └── Semantic
│       │   │   │       ├── frame-000000.png
│       │   │   │       ├── frame-000001.png
│       │   │   │       └── ...
│       │   │   ├── Pointcloud
│       │   │   │   ├── frame-000000.point.ply
│       │   │   │   ├── frame-000001.point.ply
│       │   │   │   └── ...
│       │   │   └── RGB
│       │   │       ├── frame-000000.color.png
│       │   │       ├── frame-000001.color.png
│       │   │       └── ...
│       │   └── Capture_2 / Capture_3 / ... (same structure as Capture_1)
│       └── dynamic (same structure as static)
│
└── Synthetic_Scenes
    └── Gym
        ├── static
        │   ├── Capture_1
        │   │   ├── Depth
        │   │   │   ├── depth_0.png
        │   │   │   ├── depth_1.png
        │   │   │   └── ...
        │   │   ├── Label
        │   │   │   ├── annotation_info
        │   │   │   │   ├── annotation_definitions
        │   │   │   │   │   ├── bounding box
        │   │   │   │   │   │   ├── description.txt
        │   │   │   │   │   │   ├── format.txt
        │   │   │   │   │   │   ├── id.txt
        │   │   │   │   │   │   ├── label_num.txt
        │   │   │   │   │   │   ├── name.txt
        │   │   │   │   │   │   └── spec.txt
        │   │   │   │   │   ├── bounding box 3D (same structure as bounding box)
        │   │   │   │   │   ├── instance segmentation (same structure as bounding box)
        │   │   │   │   │   └── semantic segmentation (same structure as bounding box)
        │   │   │   │   └── version
        │   │   │   │       └── info.txt
        │   │   │   ├── annotation_definitions.json
        │   │   │   ├── metric_definitions.json
        │   │   │   ├── metrics_000.json
        │   │   │   └── sensors.json
        │   │   ├── Instance
        │   │   │   ├── Instance_0.png
        │   │   │   ├── Instance_1.png
        │   │   │   └── ...
        │   │   ├── Semantic
        │   │   │   ├── Segmentation_0.png
        │   │   │   ├── Segmentation_1.png
        │   │   │   └── ...
        │   │   ├── captures_000.json
        │   │   ├── captures_001.json
        │   │   └── ...
        │   └── Capture_2 / Capture_3 / ... (same structure as Capture_1)
        └── dynamic (same structure as static)
```

Other real and synthetic scenes follow similar directory layouts.

---

### 2. Trajectory Dataset

The trajectory dataset is constructed in a similar way to the ETH/UCY datasets.  
Each row records one pedestrian at one frame in the format `frameID, pedID, x, y`.  
For each scene, the file name encodes the scene name and the valid range of the world coordinate system.

#### 2.1 Dataset Directory Structure

```text
Dataset
├── gym
│   └── gym_x[-7,7]_y[-14.4,14.8].txt
├── office
│   └── office_x[-43.6,-35.5]_y[0.25,17].txt
└── supermarket
    └── supermarket_x[-26,-3]_y[-8,8].txt
```

#### 2.2 File Format

Each line is tab-separated with the following fields:

```text
frameID    pedID    POS_X    POS_Y
```

- **`frameID`**: Frame index (typically an integer).  
- **`pedID`**: Pedestrian identifier, used to distinguish different individuals.  
- **`POS_X`**: Pedestrian position in the world coordinate system along the \(x\) axis.  
- **`POS_Y`**: Pedestrian position in the world coordinate system along the \(y\) axis.  

---

### 3. Emulator

The navigation emulator and its usage are provided in the following repository:  
[GitHub repository](https://github.com/jackyzengl/THUD-plus-plus)
