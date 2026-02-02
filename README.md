# 🧙‍♂️ Harry Potter Invisibility Cloak

A real-time invisibility effect using OpenCV and Python — inspired by Harry Potter's magical cloak!

![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 📌 About The Project

This project creates an **invisibility cloak effect** using computer vision. When you cover yourself with a blue cloth, the program makes you "invisible" by replacing the cloth area with the background — just like Harry Potter's invisibility cloak!

### How It Works

1. **Background Capture** — Captures your room/background (without you in it)
2. **Color Detection** — Detects blue color in real-time using HSV color space
3. **Masking** — Creates a mask for the blue cloth region
4. **Background Replacement** — Replaces the cloth area with stored background
5. **Magic!** — You become invisible! ✨

---

## 🎥 Demo



---

## �️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.7+ | Programming Language |
| OpenCV | Computer Vision & Image Processing |
| NumPy | Array Operations & Masking |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Webcam
- Blue cloth (bright/royal blue works best)

### Step 1: Clone the Repository

```bash
git clone https://github.com/saniaakhan9/HarryPotter-InvisibilityCloak.git
cd HarryPotter-InvisibilityCloak
```

### Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Program

```bash
python invisibility_cloak.py
```

---

## 🎮 Usage Guide

### Quick Start

1. Run the program
2. **Stay OUT of the camera frame** during the 5-second countdown
3. Wait for "Background captured successfully!" message
4. **Enter the frame** with your blue cloth
5. Cover yourself with the cloth and watch the magic! 🎩

### Controls

| Key | Action |
|-----|--------|
| `q` | Quit the program |
| `r` | Recapture background |
| `b` | View captured background |
| `m` | View detection mask |
| `s` | Side-by-side comparison view |

---

## � HSV Color Tuning

If the effect isn't working perfectly with your blue cloth, use the HSV tuner:

```bash
python hsv_tuner.py
```

1. Hold your blue cloth in front of the camera
2. Adjust the sliders until **only the cloth appears white** in the mask
3. Note the HSV values and update `invisibility_cloak.py`

---

## 💡 Tips for Best Results

| Tip | Why |
|-----|-----|
| ✅ Good lighting | Better color detection |
| ✅ Static background | Cleaner effect |
| ✅ Solid blue cloth | Easier to detect than patterns |
| ✅ Avoid blue clothing | Won't interfere with detection |
| ✅ Keep camera steady | Consistent background |

---

## 📁 Project Structure

```
HarryPotter-InvisibilityCloak/
│
├── invisibility_cloak.py   # Main invisibility cloak script
├── hsv_tuner.py            # HSV color tuning utility
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Git ignore file
```

---

## 🎓 What I Learned

- **HSV Color Space** — More robust for color detection than RGB
- **Image Masking** — Using bitwise operations (AND, OR, NOT)
- **Morphological Operations** — Opening, closing, dilation for noise reduction
- **Real-time Video Processing** — Frame-by-frame webcam manipulation
- **Background Subtraction** — Core technique for video effects

---

## 🌐 Real-World Applications

This project uses the same technique as:

| Application | Industry |
|-------------|----------|
| Green Screen / Chroma Keying | Film & VFX |
| Virtual Backgrounds | Video Conferencing (Zoom, Teams) |
| AR Filters | Social Media (Instagram, Snapchat) |
| Weather Broadcasts | Television |
| Live Streaming Backgrounds | Gaming & Content Creation |

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Sania Khan**

- GitHub: [@saniaakhan9](https://github.com/saniaakhan9)

---

## ⭐ Show Your Support

Give a ⭐ if you liked this project!

---

<p align="center">Made with ❤️ and a bit of magic! 🧙‍♂️</p>
