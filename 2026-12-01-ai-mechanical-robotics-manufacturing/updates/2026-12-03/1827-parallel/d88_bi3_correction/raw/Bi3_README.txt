                                              Bi3 Dataset
                 A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation
  Andrew Stratton1     Phani Teja Singamaneni2,3      Pranav Goyal1      Rachid Alami2      Christoforos Mavrogiannis1
         1 University of Michigan, USA   2 LAAS-CNRS, Univ. of Toulouse, France   3 INRIA, Univ. of Lorraine, France


            fluentrobotics.com/bi3dataset | arXiv:2605.06863 | github.com/fluentrobotics/Bi3 | Video




Overview                                                        their paths cross; talking was not allowed. The robot
                                                                visits a random sequence of workstations, crossing
Bi3 is a dataset of social robot navigation among               the workspace on every leg, and the sequence is mir-
groups of people in a constrained lab space. In every           rored between trials. One experiment takes about
trial, two people and one fully autonomous robot                50 min and yields about 17 min of data.
share a 3.5 × 3.5 m workspace: the people carry
blocks between perimeter workstations to build tow-
                                                                Sites and Platforms
ers while the robot travels between goals, which
forces frequent, close-quarters encounters. The data
was collected in an IRB-approved user study at two                            UM (USA)                  LAAS (France)
sites, with two robot platforms and five navigation             Robot         Stretch                   PR2
controllers, and pairs ground-truth motion with par-            Size (mm)     330×340×1410              668×668×1330
ticipants’ impressions of the robot.
                                                                Mass          24.5 kg                   226.8 kg
• Biplatform: a small Hello Robot Stretch and a                 ROS           ROS 2                     ROS 1
  large Willow Garage PR2.
                                                                Camera        Insta360                  Logitech C270
• Bicultural: participants from Ann Arbor (USA)
                                                                Onboard       RealSense D435i           —
  and Toulouse (France).
• Biperson: two humans interact with each other
  and the robot in every trial.                                 Robot Controllers
                                                                An MPPI controller (2000 samples, max 0.3 m/s) pe-
At a Glance
                                                                nalises distance to goal, personal-space intrusion and
                                                                leaving the workspace. Only the human motion pre-
Duration           10.5 h of human and robot motion             diction (HMP) model changes between trials (8-step
Participants       74 (2 per experiment)                        history, 12-step horizon, 0.4 s steps).
Experiments        37 (17 at UM, 20 at LAAS)
Trials             185 (5 per experiment)                       ID          Prediction model                           Rate
Trial length       183.7 s UM, 226.2 s LAAS                     NP          No prediction (humans ignored)             50 Hz
Tracking           OptiTrack motion capture, 120 Hz             ST          Humans as static obstacles                 50 Hz
Video              RGB 30 Hz; depth 15 Hz (UM)                  CV          Constant-velocity extrapolation            50 Hz
Control logs       Predictions, goal, command per               HST         Human Scene Transformer                    20 Hz
                   cycle                                        CoHAN       Joint human–robot planning                  8 Hz
Impressions        285 surveys, 78 comments

                                                                Data Contents
Protocol
                                                                Objective data
Each experiment had a practice trial and then five
trials, one per controller, in a balanced Latin-square           • ROS bags with motion-capture poses of the robot
order, with a survey after each trial. Each participant            and both humans.
builds two of four towers in a fixed order chosen so             • Top-down RGB video, synchronised to the bags.


Bi3 Dataset — README                                                                                                     1/2
• Egocentric depth from the Stretch’s RealSense          Key Findings
  (UM only).
• Controller logs (JSON): HMP predictions, robot         • Compared with ETH, UCY, THÖR and THÖR-
  goal and velocity command at every control cycle.        MAGNI, Bi3 has the highest spread of human
• Scene annotations: workspace boundary, work-             velocity, the lowest minimum human–human
  stations, human goals and tasks.                         distance at both sites and the highest mean hu-
                                                           man velocity at LAAS, so its trajectories are dense,
User impressions                                           fast and hard to predict.
                                                         • At LAAS the robot kept larger distances, moved
• RoSAS (9-point): Discomfort and Competence
                                                           faster and less smoothly, and took less direct paths
  items.
                                                           than at UM.
• NASA-TLX (21-point): all six workload items.
                                                         • CV, HST and CoHAN produce similar motion
• Open-ended comments after each trial.
                                                           statistics but very different user ratings, so motion
                                                           metrics alone do not capture social acceptability.
File Layout
Trajectory JSONs, as expected by the official code:      Intended Uses
Bi3/jsons/
  um/{experiment}/{condition}.json          # um1-um17
                                                         • Human motion prediction in dense, close-quarters
  laas/{experiment}/{condition}.json # laas1-laas20        scenes.
                                                         • Learning social navigation policies, including from
Each file is a list of per-cycle records with time,
                                                           robot failures.
robot_state and agent_states; the first two entries
                                                         • Preference and reward learning from first-hand
of each state are (𝑥, 𝑦) in metres.
                                                           user ratings.
Standard splits (by experiment)                          • Studying embodiment and cultural effects (note:
                                                           robot and site vary together).
Split    UM                           LAAS

train    1–13                         1–14               Citation
val      14–15                        15–17
                                                         @inproceedings{stratton2026bi3dataset,
test     16–17                        18–20                  author    = {Stratton, Andrew and Singamaneni,
                                                                         Phani Teja and Goyal, Pranav and
                                                                         Alami, Rachid and Mavrogiannis,
Quick Start                                                              Christoforos},
                                                             title     = {Bi3: A Biplatform, Bicultural,
The repository is based on AutoBots. The converter                       Biperson Dataset for Social Robot
resamples tracks to 2.5 Hz and cuts windows of 9                         Navigation},
                                                             booktitle = {Proc. IEEE Int. Conf. on Robotics
observed and 12 future steps.
                                                                         and Automation (ICRA)},
                                                             year      = {2026}
git clone https://github.com/fluentrobotics/Bi3          }
pip install -r Bi3/requirements.txt
python datasets/bi3/create_data_npys.py \
 --bi3-root /path/to/Bi3 \                               Ethics, License and Contact
 --output-root /path/to/Bi3/trajectory_prediction
python train.py    --config default_train.yaml           Collected under UM IRB HUM00259961 and
python evaluate.py --config default_eval.yaml
                                                         Université Toulouse Ethics Approval 2024 917 with
                                                         informed consent. Code is released under the BSD
                                                         3-Clause license. Funded in part by Horizon Europe
                                                         grant 101070596 (euROBIN).
                                                         Contact: arstr@umich.edu · ptsingaman@laas.fr ·
                                                         cmavro@umich.edu




Bi3 Dataset — README                                                                                          2/2
