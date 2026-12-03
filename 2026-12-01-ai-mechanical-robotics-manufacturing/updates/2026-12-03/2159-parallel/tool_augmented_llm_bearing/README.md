# Tool-augmented LLM bearing diagnosis: independent delivery audit

## Identity and release chronology

- Peer-reviewed article: *Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing*, **23 November 2026**, DOI [10.3390/info17121197](https://doi.org/10.3390/info17121197).
- Official analysis artifact: Zenodo fixed record [10.5281/zenodo.24069799](https://doi.org/10.5281/zenodo.24069799), published **9 November 2026**. The landing API has no `metadata.version`; the file and internal README identify **v1.3**.
- Official ZIP: 4,544,377 bytes; MD5 `caec1232a32eacb28d0a53df63e59e4d`; SHA-256 `d8e0cee9b1788c64c1b3de4b28cb8926671381900d738086863dcfca64c1b9c7`.
- Licence: MIT for code; CC BY 4.0 for results, tables and figures. Raw Paderborn data are CC BY-NC 4.0. The XJTU-SY author page permits public research use but does not state a standard licence, so those raw signals are not redistributed here.

## Actual experiment

The benchmark compares a classical peak matcher, a three-class CNN, an LLM without tools, a single ReAct agent, a post-hoc single agent under the rules, a five-agent rule-verified system, a rules-only pipeline, and five ablations. LLM backbones are Qwen3-8B, Qwen3-14B and Granite 3.3 8B Instruct, run with 4-bit NF4 quantisation and greedy decoding.

The split is by whole bearing. Training uses nine Paderborn bearings and development uses five. Testing uses six Paderborn bearings at seen settings, the **same six bearings** at an unseen speed, twelve different real-damage Paderborn bearings, and all fifteen XJTU-SY bearings. Thus the 60-case unseen-speed group is an operating-condition shift, not an unseen-entity test. The effective units are 18 bearings in the principal E1 comparison and 33 bearings overall, rather than 220 or 360 independent machines.

## Recomputed result and scope correction

Run `python audit_results.py`. From the official `all_cases.csv`:

- Principal E1 (seen + real damage): MAS 148/220 = **0.6727**, reported as 0.673; peak matcher and rules-only are 0.664, and the single ReAct agent is 0.359.
- All four groups: MAS 205/360 = **0.5694**. Group accuracies are 0.7500 seen, 0.4333 unseen-speed, 0.5800 real damage, and 0.3875 XJTU-SY.
- The article abstract's wording “On 360 test cases ... reached 0.673” should not be read as 0.673 on all 360 cases. Table 5 and the released rows show that 0.673 is the 220-case E1 metric.
- The post-hoc B3-rules system reaches 0.655 on E1, while rules-only reaches 0.664; the language-model layer is not the source of diagnostic accuracy.
- In the statement audit, **151 of 271** checked statements are contradicted by their cited tool outputs, spread across **79 of 100** audited reports. Correct quoted values therefore do not imply correct interpretations.

## Reproducibility boundary

The selected official result tables, frozen hash manifest, archive README, Zenodo metadata and licences are retained here. Raw vibration signals and full LLM logs are kept at the official sources. The archive's current v1.3 adds a post-review single-agent-with-rules experiment; the original main runs use v1.1, and the Granite parser rerun uses v1.2. These revisions must not be collapsed into one preregistered experiment.
