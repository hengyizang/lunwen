# GroundFoil 二维翼型扫描

Muhammad Taimoor Aslam Sial 发布的 v1.1，采用 CC BY 4.0。该数据用于检验地面效应流场与气动力代理模型。开发集有 6,886 个收敛工况，另有 102 个收敛的留出测试工况。本目录复原补充扫描的成员目录，覆盖从留出组抽取的 6 个翼型、22 组扫描。264 个工况中 242 个收敛、22 个未收敛。气动力数值和网格场见发布方的原始文件。作者采用的 U-Net 方法源于 Thuerey 等人的工作。[数据与引用](https://doi.org/10.5281/zenodo.24537289) · [相关方法](https://doi.org/10.2514/1.J058291) · [许可](https://creativecommons.org/licenses/by/4.0/)

`groundfoil_sweep_convergence.csv` 的离地高度/弦长按原文件名保留三位小数，各行附原始 NPZ 成员路径。使用作者发布的 ZIP 文件可运行 `python groundfoil_convergence.py sweep_peaks.zip groundfoil_sweep_convergence.csv` 重建表格。本次已将在线成员目录按不同顺序重放，核对 264 行输出一致。本次检验范围是文件目录与收敛标签。[ZIP 在线目录](https://zenodo.org/records/24537289/preview/sweep_peaks.zip?include_deleted=0)
