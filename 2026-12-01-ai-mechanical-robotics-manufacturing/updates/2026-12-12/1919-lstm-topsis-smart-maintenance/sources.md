# P265 一手来源与核验入口

1. Springer Nature出版方全文（文章身份、首次在线日期、摘要实验、方法、数据可用性、限制、许可）
   https://link.springer.com/article/10.1007/s00170-026-19478-4
2. DOI
   https://doi.org/10.1007/s00170-026-19478-4
3. Zenodo软件/分析复现包 v1（2026-10-23；CC BY 4.0；1.4 MB；MD5见官方页）
   https://zenodo.org/records/23604927
   https://doi.org/10.5281/zenodo.23604927
4. NASA Ames Prognostics Data Repository（官方数据目录；Turbofan Engine Degradation Simulation Data Set）
   https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/
   直接下载链接由NASA页面列出：https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip
5. NASA Open Data Portal（license not specified的相关prognostics目录元数据）
   https://data.nasa.gov/dataset/prognostics
6. Case Western Reserve University Bearing Data Center（官方原始轴承数据入口）
   https://engineering.case.edu/bearingdatacenter
7. SMART Lab / University of Michigan CNC Mill Tool Wear（论文引用的公开Kaggle入口）
   https://www.kaggle.com/datasets/shasun/tool-wear-detection-in-cnc-mill

## 本轮交叉核对
- Springer页面明确Published/Version of Record 2026-11-17、DOI、五seed LSTM/BiLSTM/GRU消融、C-MAPSS 100 train engines/100 test engines、CWRU 178 test windows、CNC 18 experiments及未来工作限制。
- Springer数据可用性声明：三个原始数据源开放访问；完整实现/处理数据通过补充材料或Zenodo；没有声称NASA/CWRU/CNC数据许可自动相同。
- Zenodo官方记录：v1、2026-10-23、1.4MB、CC BY 4.0、MD5 a7dec1b71b87f2c58c889c759dfa8c15。
- NASA官方页面说明Turbofan dataset来源于NASA Ames PCoE，并提供ZIP；NASA目录的部分数据许可元数据未指定，故不擅自标为CC0/CC BY。
