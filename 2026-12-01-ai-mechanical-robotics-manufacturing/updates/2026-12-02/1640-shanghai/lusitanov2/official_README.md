# LUSITANOv2 Dataset

This repository contains a YOLO-style object detection dataset with one class:

- `defect`

## Directory layout

```text
LUSITANOv2/
  images/
    train/
    val/
    test/
  labels/
    train/
    val/
    test/
  dataset.yaml
  README.md
```

## Annotation format

Annotations use YOLO text files with one object per line:

```text
<class_id> <x_center> <y_center> <width> <height>
```

Coordinates are normalized to the image width and height.

## Splits

- Train images: 17,596
- Val images: 5,012
- Test images: 2,512
- Train labels: 8,888
- Val labels: 2,518
- Test labels: 1,248

## Notes

- Images are stored as `.tif`.
- Some images may intentionally have no annotation file if they contain no labeled defect.
- Training runs, caches, and model weights are excluded from the public release bundle.

## Citation

Add the final citation before publishing on Zenodo and Hugging Face.

## License

Choose and state the final dataset license before publishing.

## Source and collection

Document:

- how the images were collected
- what each split represents
- annotation procedure and quality control
- known limitations or biases
- any privacy, legal, or usage restrictions
