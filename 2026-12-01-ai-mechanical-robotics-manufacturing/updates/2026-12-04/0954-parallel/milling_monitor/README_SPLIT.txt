分卷文件说明 / Split-archive instructions

01_Data.zip.001 至 01_Data.zip.013：13份，共6,040,594,869字节。
02_Code_and_results.zip.001 至 02_Code_and_results.zip.003：3份，共1,329,449,257字节。
每份最大500,000,000字节（500 MB，约476.84 MiB）；分卷有效载荷合计7,370,044,126字节。

这些文件是原ZIP的连续字节分卷，并非16个可独立解压的ZIP。拆分未改变原压缩包内容。
上传时选择这16个分卷及本目录的说明、清单、校验和合并工具。不要重复加入Date.zip、原两个ZIP或合并后的RESTORED目录。
可以逐个或少量分批传输。拆分不会增加网络上行带宽；若某一文件传输失败，只需重传该文件。

Windows恢复方法
1. 将全部16个分卷、parts_manifest.json、MERGE_PARTS.ps1和Merge_Windows.cmd放在同一文件夹。
2. 双击Merge_Windows.cmd。工具逐份验证SHA-256、按编号合并，并验证原ZIP的SHA-256。
3. 两个恢复后的ZIP保存在RESTORED子目录，需额外约7.38 GB磁盘空间；解压还需更多空间。
4. 将RESTORED内两个ZIP解压到同一目录，合并ESWA_41633_reproducibility文件夹，再按其中README.txt运行。
5. 若合并失败，按提示检查缺失或校验不符的分卷。工具不会覆盖已有的不同文件。

命令行也可运行：
powershell -NoProfile -ExecutionPolicy Bypass -File .\MERGE_PARTS.ps1

Cross-platform restoration
Download every volume of each archive and concatenate the volumes in ascending numeric order as binary data. Save the result under the original archive name. Check its byte count and SHA-256 against parts_manifest.json before extracting. Both restored ZIPs share the same extraction root.

File information
FILE_DESCRIPTIONS.csv describes each uploaded file. parts_manifest.json records volume order, sizes, volume hashes and original archive hashes. SHA256SUMS.txt contains checksums for the files in this directory. Detailed descriptions of the archived research files remain inside the restored ZIPs.
