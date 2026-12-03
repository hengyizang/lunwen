# NavOCR 交付说明

本目录依据官方HF发布的CC BY-NC 4.0保存标注，不复制图像：

- `instances_test_30aa3a81….json`：论文使用的v1.0，1,554图、1,695框。
- `instances_test_a69694eb….json`：当前main，1,554图、1,682框。
- `v1.0_removed_duplicate_boxes.json`：两版差分的13个被删除框。
- `navocr_v1.0.1_annotations_clean.csv`：当前标注展开为1,682行，可直接按image_id分组检查。
- `text_selection_benchmark_text_string_label.txt`：304图文本选择标签；这些图嵌套在检测集内。

完整图像约531MB，从<https://huggingface.co/datasets/ML2/navocr-testsets>取得。论文的15k网页训练图未公开，故本目录支持测试集评估和版本差分，不声称重建完整训练集。
