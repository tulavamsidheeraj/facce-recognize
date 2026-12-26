# Face Recognition with OpenCV & dlib

A Python face-recognition pipeline built with OpenCV, `face_recognition` (`dlib`), and `pickle` serialization. It encodes a labeled dataset of faces into 128-dimensional embeddings and matches new images against those saved encodings.

## Project Structure

```text
Face Recog/
├── dataset/                # Subfolders named after each person containing their photos
│   ├── person_1/
│   └── person_2/
├── encode_faces.py         # Generates facial embeddings and saves encodings.pickle
├── recognize_faces.py      # Loads encodings.pickle and recognizes faces in test images
├── encodings.pickle        # Generated automatically after running encode_faces.py
├── .gitignore
└── README.md
```

## Prerequisites & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install opencv-python face_recognition imutils
   ```
   *(Note: `face_recognition` requires `dlib`, which may need CMake and C++ build tools on Windows if a prebuilt wheel isn't available.)*

## Usage

### 1. Prepare Your Dataset
Place photos inside `dataset/`, organized into one subfolder per person. The subfolder name is used as the label for every image inside it:
```text
dataset/
├── alice/
│   ├── 01.jpg
│   └── 02.jpg
└── bob/
    ├── 01.jpg
    └── 02.jpg
```

### 2. Encode Faces (Generate `encodings.pickle`)
Run `encode_faces.py` to detect faces, compute embeddings, and serialize them to disk:

```bash
# Fast CPU mode (recommended without an NVIDIA GPU)
python encode_faces.py --dataset dataset --encodings encodings.pickle --detection-method hog

# Deep-learning CNN mode (requires NVIDIA CUDA GPU for practical speed)
python encode_faces.py --dataset dataset --encodings encodings.pickle --detection-method cnn
```

- `encodings.pickle` is created automatically at the very end of the script after all images are processed.
- Re-run this script whenever you add or remove people/images in `dataset/`.

### 3. Recognize Faces
Run `recognize_faces.py` against a test image using the generated pickle file:

```bash
python recognize_faces.py --encodings encodings.pickle --image path/to/test.jpg --detection-method hog
```

## Detection Methods: HOG vs. CNN

| Method | Best For | Speed on CPU | GPU Support |
| --- | --- | --- | --- |
| **`hog`** | Clear, front-facing photos on CPU | Fast (~0.2–0.5s/image) | CPU only |
| **`cnn`** | Angled, dimly lit, or occluded faces | Slow (~3–15s+/image) | NVIDIA CUDA only |

> **Hardware Note:** Standard `dlib`/`face_recognition` builds do **not** accelerate `cnn` on AMD Radeon integrated GPUs. Use `--detection-method hog` on CPU-only or AMD iGPU machines.

## Troubleshooting

- **Slow encoding / CPU looks stuck:** Make sure you pass `--detection-method hog`. The script defaults to `cnn`, which is very slow on CPUs.
- **No faces matched / `"Unknown"`:** Verify `encodings.pickle` isn't empty (ensure faces were clearly visible in the training photos).
- **Large files on GitHub:** Keep `dataset/`, `encodings.pickle`, and `venv/` listed in `.gitignore` so you don't push private photos or local environments.

## Acknowledgments
Inspired by the [PyImageSearch Face Recognition with OpenCV, Python, and Deep Learning](https://pyimagesearch.com/2018/06/18/face-recognition-with-opencv-python-and-deep-learning/) tutorial.