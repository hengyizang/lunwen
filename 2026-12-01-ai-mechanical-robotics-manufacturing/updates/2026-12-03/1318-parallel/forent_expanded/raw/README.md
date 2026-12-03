# ForEnt: Go2 forest entrapment dataset

ForEnt provides multimodal recordings of forest traversal and entrapment. The dataset contains sixteen forward and reverse sequences collected with an instrumented Unitree Go2 EDU quadruped robot at eight sites in Southampton Common, UK, covering approximately 2.5 km of estimated travel.

Recordings include synchronised RGB-D images, LiDAR, inertial measurements, joint states and commands, foot-force measurements, power measurements and third-person video. Temporal annotations mark entrapment intervals, their types (collision, dragging, entanglement and suspension), and controller and physical interventions. Individual and consensus annotations are provided alongside calibration parameters, synchronisation metadata, estimated trajectories, per-sequence 3D maps and missing-message records.

Shared calibration, documentation and tools are in `common.zip`.

DOI: [10.5281/zenodo.23802853](https://doi.org/10.5281/zenodo.23802853)

Code: [github.com/gatjungk/ForEnt-code](https://github.com/gatjungk/ForEnt-code), [doi:10.5281/zenodo.23811423](https://doi.org/10.5281/zenodo.23811423)

Website: [gatjungk.github.io/ForEnt-View](https://gatjungk.github.io/ForEnt-View/)

## Layout

```
README.md
common/
  calibration/        extrinsics.yaml, go2.urdf (+ its licence), d435i_color.yaml, d435i_depth.yaml, *_imu.yaml
  topics.yaml         every topic: type, rate, frame, units
  tools/              export_sequence.py, lowstate_clock.py, requirements.txt, msgs/ (message definitions)
  labelling_guide/    README.md (definitions and rules), examples/ (one MP4 per type)
videos/
  site_N_k.mp4        third-person video
site_N/
  site_N_k/           one walk: N = site, k = 1 forward, 2 reverse
    site_N_k.mcap     the robot's recording (ROS 2 bag, MCAP)
    sequence.yaml     site, direction, route, start, duration, distance, per-stream message counts and gaps
    time_sync.yaml    clock parameters for every stream
    trajectory.csv    pose, velocity and quality flags at 10 Hz
    map.pcd           LiDAR point-cloud map in the trajectory's frame
    gaps.csv          every interval with missing messages, for every stream
    annotations/      A1.yaml, A2.yaml (one per annotator), consensus.yaml
```

On Zenodo, each site is one zip (`site_N.zip`, which unzips to `site_N/` with both walks), `common.zip` holds `common/`, and `videos.zip` holds `videos/`. Unzip all zips into one folder.

| Site | Forward | Reverse | Route |
|---|---|---|---|
| 1 | `site_1_1` | `site_1_2` | loop |
| 2 | `site_2_1` | `site_2_2` | loop |
| 3 | `site_3_1` | `site_3_2` | loop |
| 4 | `site_4_1` | `site_4_2` | loop |
| 5 | `site_5_1` | `site_5_2` | loop |
| 6 | `site_6_1` | `site_6_2` | one-way |
| 7 | `site_7_1` | `site_7_2` | loop |
| 8 | `site_8_1` | `site_8_2` | loop |

## Time

**Every time in this release is recording time: Unix time in seconds on the clock of the computer (Jetson Orin Nano) that recorded the bags.** Trajectories, maps, annotations, gaps and video offsets all use it.

The table shows how to obtain recording time for each stream; the per-walk parameters are in `site_N/site_N_k/time_sync.yaml`.

| Stream | Recording time |
|---|---|
| `/livox/*`, `/camera/*` | header stamp (LiDAR: start of the scan; each point has `offset_time` in ns after `timebase`) |
| `/lowstate` | `tick / 1000 + c`, with `c` per walk, found by aligning the Go2 and MID-360 gyroscopes as in Kalibr [5] (`common/tools/lowstate_clock.py`) |
| `/lowcmd` | the time of the `/lowstate` message recorded just before it; where two commands follow one state, they are spaced evenly up to the next state |
| `/wirelesscontroller` | none; published only while the joystick is in use, and the same joystick values are in `/lowstate` (`wireless_remote`) |
| `/utlidar/robot_odom` | header stamp on the Go2's own clock; add `lag_vs_mid360` to match the MID-360 (measured on yaw rate, to about 0.1 s) |
| third-person video | frame time (presentation time from the start of the file) + `offset_s` |

The colour camera has a rolling shutter: the middle image row is exposed about 35 ms after the timestamp (row r at stamp + 4 ms + r x 0.128 ms). The depth camera has a global shutter, and its timestamp is the end of exposure.

`common/tools/export_sequence.py` applies all of these corrections and writes a `time_s` column for every stream.

**Do not use the bags' own message timestamps.** rosbag2 stores the time the recorder received each message, which is about 2 s after the scan for the LiDAR and up to 10 s late for `/lowstate`.

## Bags

Each bag contains every recorded message with its original timestamp, except the Go2's built-in LiDAR (`/pointcloud`), which was excluded because collisions between the spinning sensor and obstacles made its data unusable. The bags were recorded as ROS 2 Foxy SQLite bags and converted losslessly to MCAP with zstd compression. `common/topics.yaml` lists every topic with its type, rate, frame and units.

- Images are stored as PNG, so decoding gives back exactly the recorded pixels; every other message is byte-for-byte identical to the recorded one. Colour: `cv2.imdecode(np.frombuffer(msg.data, np.uint8), cv2.IMREAD_UNCHANGED)` (BGR). Depth: skip the first 12 bytes of `msg.data` (the compressedDepth header), then decode in the same way.
- Each MCAP file is self-contained and includes the definitions of every message type. For building ROS packages, `common/tools/msgs/` contains the custom types used in the bags, copied unchanged with their licences: `unitree_go/` (`LowState`, `LowCmd`, `WirelessController`, `MotorState`, `MotorCmd`, `IMUState`, `BmsState`, `BmsCmd`) from [unitree_ros2](https://github.com/unitreerobotics/unitree_ros2) (BSD-3-Clause), and `livox_ros_driver2/` (`CustomMsg`, `CustomPoint`) from [livox_ros_driver2](https://github.com/Livox-SDK/livox_ros_driver2) (MIT).
- Joint order: FR, FL, RR, RL x (hip, thigh, calf); `foot_force`: FR, FL, RR, RL. The joystick is in `wireless_remote` (float32 at bytes 4 lx, 8 rx, 12 ry, 20 ly).
- Camera intrinsics and sensor transforms are in `common/calibration/`, as the bags have no `camera_info` or `/tf`.
- All three accelerometers (Go2, MID-360, D435i) saturate at about 4 g, which happens during falls.

## Gaps

`gaps.csv` lists every interval in which messages of a stream are missing, defined as an interval between consecutive messages longer than 1.5 times the stream's period (the median interval in that walk). The columns are `topic`, `start_s`, `end_s`, `length_s` and `missing_est` (= round(length / period) - 1). Per-stream totals are under `recording` in `sequence.yaml`. `/lowcmd` and `/wirelesscontroller` have no timestamps and are not listed; `/lowcmd` is missing wherever `/lowstate` is.

## Trajectories

Each walk has one pose per LiDAR scan (10 Hz), estimated with LiDAR-leg-inertial odometry (Leg-KILO [1], using the MID-360, the Go2 joint encoders, foot forces and body IMU) followed by a per-walk pose graph (GTSAM [2]). Each walk uses only its own data.

The pose is that of the Go2 trunk centre (`go2_base`; x forward, y left, z up) at the end of its LiDAR scan. The world frame is gravity-aligned (z up), with its origin at the first pose and x along the robot's initial heading. The LiDAR pose is the body pose multiplied by `go2_base` -> `mid360` from `common/calibration/extrinsics.yaml`.

| Column | Unit | Meaning |
|---|---|---|
| `t` | s | recording time |
| `x y z` | m | body position in the world frame |
| `qx qy qz qw` | - | body orientation (world <- body) |
| `roll_deg pitch_deg yaw_deg` | deg | the same orientation as Euler angles (ZYX) |
| `vx_body vy_body vz_body` | m/s | velocity in the body frame (forward, left, up), from the position change between t - 0.25 s and t + 0.25 s; blank where those poses are more than 1 s apart |
| `speed_xy` | m/s | horizontal speed |
| `yaw_rate` | rad/s | turn rate |
| `flag` | - | `;`-separated flags, empty when none apply |

| Flag | Meaning | Velocity |
|---|---|---|
| `lidar_dropout` | MID-360 outage (LiDAR gap >= 0.5 s, or a burst of IMU gaps); the motion across it was checked against the LiDAR unless also `unverified` | use |
| `unverified` | a dropout in which the LiDAR could not confirm the odometry | use with care |
| `odometry_replaced` | the odometry disagreed with the LiDAR; positions are interpolated between LiDAR-registered ends | do not use |
| `fall` | the robot fell or rolled over | - |

No poses are given while the LiDAR is off, but the positions on either side of a dropout are valid. `odometry_replaced` and long `unverified` spans often coincide with entrapments, where the legs keep stepping while the robot is stuck.

## Maps

`map.pcd` is the walk's LiDAR map, built by placing the MID-360 scans along the trajectory, in the trajectory's world frame. It is a binary PCD file (PCL, Open3D, CloudCompare).

- Each point is placed at its own time, removing the motion during the 100 ms sweep. Only spans where the trajectory is trusted are used: not `unverified`, `odometry_replaced` or `fall`, and not across a LiDAR outage.
- Points nearer than 0.7 m (the robot itself) or farther than 40 m are removed.
- The map is a 5 cm voxel grid with one point per occupied voxel, at the mean of its points. The fields are `x y z` (m), `reflectivity` (mean, 0-255) and `scans` (the number of scans that hit the voxel).
- Moving objects (the people walking with the robot) are removed with DUFOMap [3].
- In `site_4_2`, the trajectory between recording times 1787765242 and 1787765308 s (about 645-710 s into the walk) is offset by up to 0.36 m after a LiDAR outage during a long entrapment, and is flagged `unverified`.

## Annotations

Two annotators labelled every walk independently (`annotations/A1.yaml`, `annotations/A2.yaml`), and then agreed the final labels in a joint pass (`annotations/consensus.yaml`, same format). Each entrapment has a start and end, one or more types (`collision`, `dragging`, `entanglement`, `suspension`), a `fall` flag, a `severity` (2 with a physical intervention, otherwise 1) and any controller or physical interventions. Times are given in recording time (`time_s`) and in seconds from the bag's first message (`rel_s`). The definitions, labelling rules and an example clip of each type are in `common/labelling_guide/README.md`.

## Calibration

- `extrinsics.yaml`: one frame tree, go2_base -> go2_imu -> mid360, then mid360 -> mid360_imu and mid360 -> d435i_color -> d435i_depth -> d435i_imu. Each transform gives `p_parent = R * p_child + t` (metres), its method and its uncertainty.
- `go2.urdf`: the Unitree Go2 description (leg kinematics, joint limits, inertias; licence in `go2_urdf_LICENSE.txt`) with the sensor frames attached; `go2_base` and `go2_imu` are its base and IMU links.
- `d435i_color.yaml`, `d435i_depth.yaml`: camera intrinsics at 640 x 480. The colour camera's rolling-shutter line delay is in `d435i_color.yaml`.
- `d435i_imu.yaml`, `mid360_imu.yaml`, `go2_imu.yaml`: noise densities and random walks.

Kalibr [4, 5] was used for the colour camera intrinsics, the camera-IMU and IMU-IMU extrinsics and the colour camera timing, FAST-Calib [6] for the LiDAR-camera extrinsics, and allan_variance_ros [7] for the IMU noise.

## Software

All files use open formats, and no ROS installation is needed.

| Files | Open with (Linux, macOS, Windows) |
|---|---|
| `site_N_k.mcap` | Foxglove (desktop or web); Python `rosbags` (0.11); ROS 2 Jazzy, or Humble with `ros-humble-rosbag2-storage-mcap` |
| `site_N_k.mp4` | any video player (H.264) |
| `map.pcd` | CloudCompare, Open3D, PCL |
| YAML, CSV, zip | any text editor, spreadsheet or zip tool |

`common/tools/export_sequence.py` exports one walk to PNG (colour and depth frames), NumPy (one file per LiDAR scan) and CSV (both IMUs, the Go2 odometry, `/lowstate`, `/lowcmd` and the video frames), each with a `time_s` column in recording time:

    pip install -r common/tools/requirements.txt
    python common/tools/export_sequence.py . site_2_2 exported

It needs Python 3.10 or newer (tested on Ubuntu 22.04 with Python 3.10 and 3.13); `av` is only used for the video frame times.

## Privacy

The robot's recordings are not blurred. In the videos, people who were not part of the team (in the background of `site_2_1`, at about 219-237 s) are blurred, as is the ID card on the handler's lanyard wherever it is in view. The videos were re-encoded (H.264, CRF 30, 1920 x 1080, 23.976 fps) with the sound removed, and every frame keeps its original time.

## Licence

The dataset is released under CC BY 4.0. `common/calibration/go2.urdf` is from Unitree Robotics under the licence in `go2_urdf_LICENSE.txt`. The message definitions in `common/tools/msgs/` keep their own licences (`LICENSE.txt` in each folder).

## References

[1] G. Ou, D. Li, H. Li. Leg-KILO: Robust Kinematic-Inertial-Lidar Odometry for Dynamic Legged Robots. IEEE Robotics and Automation Letters 9(10), 8194-8201, 2024. doi:10.1109/LRA.2024.3440730

[2] F. Dellaert and GTSAM contributors. GTSAM. https://gtsam.org

[3] D. Duberg, Q. Zhang, M. Jia, P. Jensfelt. DUFOMap: Efficient Dynamic Awareness Mapping. IEEE Robotics and Automation Letters 9(6), 5038-5045, 2024. doi:10.1109/LRA.2024.3387658

[4] P. Furgale, J. Rehder, R. Siegwart. Unified Temporal and Spatial Calibration for Multi-Sensor Systems. IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), 1280-1286, 2013. doi:10.1109/IROS.2013.6696514

[5] J. Rehder, J. Nikolic, T. Schneider, T. Hinzmann, R. Siegwart. Extending kalibr: Calibrating the Extrinsics of Multiple IMUs and of Individual Axes. IEEE International Conference on Robotics and Automation (ICRA), 4304-4311, 2016. doi:10.1109/ICRA.2016.7487628

[6] C. Zheng, F. Zhang. FAST-Calib: LiDAR-Camera Extrinsic Calibration in One Second. arXiv:2507.17210, 2025.

[7] allan_variance_ros. https://github.com/ori-drs/allan_variance_ros
