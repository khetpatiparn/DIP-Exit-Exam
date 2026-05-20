# DIP Exit Exam - Digit Decoding Pipeline

This project is a small digital image processing (DIP) pipeline that reads a photographed panel, aligns it with homography, enhances contrast, binarizes, and decodes six digits using a 9x7 grid template and a shifted Hamming distance match. The full workflow is implemented in [DIP_EXIT_EXAM.py](DIP_EXIT_EXAM.py).

## What It Does

- Loads the input photo and performs perspective correction (homography).
- Converts to grayscale and applies histogram equalization.
- Thresholds and inverts the image to isolate digits.
- Extracts six digit ROIs and converts each into a 9x7 binary grid.
- Matches grids against templates for digits 0-9 using shifted Hamming distance.
- Saves intermediate results in the output folder for inspection.

## Requirements

- Python 3.x
- OpenCV (`opencv-python`)
- NumPy

Install dependencies:

```bash
pip install opencv-python numpy
```

## Usage

Place the input image in the project folder (default example is [Photo 24-11-2020, 16 57 03.jpg](Photo%2024-11-2020,%2016%2057%2003.jpg)), then run:

```bash
python DIP_EXIT_EXAM.py
```

## Outputs

All intermediate and final images are saved to the `output_steps` folder, including:

- Original image
- Homography-aligned image
- Grayscale + equalized images
- Threshold + inverted images
- ROI crops and 9x7 grid visualizations
- Final image with decoded digits overlaid

## Configuration

You can adjust these parameters in [DIP_EXIT_EXAM.py](DIP_EXIT_EXAM.py) to fit a new input image:

- `FILE_IMAGES`: input filename
- `TOP_LEFT`, `TOP_RIGHT`, `BOTTOM_RIGHT`, `BOTTOM_LEFT`: homography source points
- `WIDTH`, `HEIGHT`: target aligned image size
- ROI coordinates and offsets for each digit
