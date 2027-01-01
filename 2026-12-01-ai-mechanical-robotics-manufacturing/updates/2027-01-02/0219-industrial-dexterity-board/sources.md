# Primary-source register — Industrial Dexterity Benchmark

Checked: 2027-01-02 02:19 Asia/Shanghai

1. Paper / arXiv record: https://arxiv.org/abs/2607.14021
   - Identity, first submission 2026-07-15 and revision history; methods and reported real-robot ablation.
   - arXiv DOI: https://doi.org/10.48550/arXiv.2607.14021

2. Analog Devices / Analog Garage article, 2026-08-28:
   https://developer.analog.com/blogs/industrial-dexterity-benchmark-learned-policies-for-contact-rich-assembly
   - Three board descriptions; AG-iDP3 architecture; six configurations and 48 trials/configuration; result table; approximately 100 teleoperation demonstrations per task phase; explicit pointer to board design repository and CC BY-SA design-file statement.

3. Analog Devices-maintained public benchmark board repository:
   https://github.com/analogdevicesinc/ag-industrial-dexterity-benchmarks
   - README lists the three board folders, BOM, instructions, scoring metrics, fabrication and CAD/source assets; Git LFS note; root CC-BY-SA-4.0 badge and instruction to consult each board's own LICENSE.
   - This repository is used only to verify the existence/scope/licensing of the board-design release, not as the source for the research topic or AI experimental claims.

4. Author Zhiwu Zheng research page:
   https://sites.google.com/view/zhiwuzheng/research/robot-learning-for-manipulation
   - Author-side summary of AG-iDP3 modality fusion and 78% vs 36% result.

Important scope distinction: the public physical-board assets are not the raw teleoperation dataset. No dataset release URL or dataset-specific license was verified for the training demonstrations and synchronized sensor recordings. No raw archive checksum is claimed.
