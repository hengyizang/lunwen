---
task_categories:
- object-detection
---

## Short Summary
TiROD is an Object Detection Dataset collected with the ESP32-cam mounted on a small mobile robot.
TiROD contains 5 distinct domains each with 2 type of illumination levels; it is designed to benchmark Continual Object Detection Algorithms.

For more informations please refer to:
* [Website](https://pastifra.github.io/TiROD/)
* [Code](https://github.com/pastifra/TiROD_code)
* [Paper PDF](https://arxiv.org/pdf/2409.16215)

## 📊 Dataset Information

| Attribute        | Description                                              |
|------------------|----------------------------------------------------------|
| **Name**         | TiROD                                                    |
| **Number of Images** | 17.4K                                                |
| **Images Size** |    640x480x3                                              |
| **Number of Classes** | 13                                                  |
| **Data Format**  | png                                                      |
| **Annotations**  | COCO format                                              |

## 📂 Folder Structure:

```
TiROD
├── Domain1
│   ├── High
│   │   ├── annotations
│   │   │   ├── train.json
│   │   │   ├── val.json
│   │   │   ├── test.json
│   │   ├── images
│   │   │   ├── train
│   │   │   │   ├── frame1.png
│   │   │   │   ├── ...
│   │   │   ├── val
│   │   │   │   ├── ...
│   │   │   ├── test
│   │   │   │   ├── ...
│   ├── Low
│   │   ├── ...
├── ...
└── docs
    └── README.md
```