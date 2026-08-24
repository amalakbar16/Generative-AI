# Proyek Akhir: Generative Image Suite — Belajar Fundamental Generative AI

Proyek ini mencakup dua notebook: **Pipeline** (eksperimen + riset) dan **Streamlit** (interface aplikasi). Target: **nilai Advanced (4 poin) di semua 3 kriteria** = Nilai Akhir 4 = Bintang 5.

---

## User Review Required

> [!IMPORTANT]
> **Target Nilai**: Plan ini dirancang untuk meraih **Advanced (4 pts)** di semua kriteria. Semua ketentuan Basic → Skilled → Advanced akan dipenuhi secara berurutan.

> [!WARNING]
> **Environment: Google Colab (GPU T4 Free Tier)** — GPU lokal adalah AMD Radeon yang **tidak mendukung CUDA**. Stable Diffusion membutuhkan CUDA untuk berjalan efisien di GPU. Tanpa CUDA, generate 1 gambar bisa memakan 30+ menit di CPU. Oleh karena itu, **eksekusi notebook dilakukan di Google Colab** dengan runtime GPU T4.

> [!NOTE]
> **Workflow Antigravity + Colab**:
> - **Antigravity** digunakan untuk menulis dan menyiapkan kode di file `.ipynb` secara lokal
> - File `.ipynb` kemudian di-**upload ke Google Colab** untuk dijalankan
> - Setelah selesai, **download kembali** file `.ipynb` yang sudah memiliki output

> [!IMPORTANT]
> **Gambar Referensi Inpainting (Kriteria 2)**: Target inpainting adalah menambahkan "broken satellite" ke gambar yang dihasilkan dari Kriteria 1. Prompt dan seed=9 disesuaikan secara trial-and-error hingga hasil mendekati gambar contoh.

> [!NOTE]
> **Submission yang TIDAK boleh**: Tidak mengubah struktur template (section headers harus tetap ada), tidak boleh menambahkan fitur di luar instruksi, tidak boleh menggunakan model selain SD v1-5 dan SD inpainting.

---

## Keputusan Desain

### ✅ Keputusan Final

**1. Environment**: Google Colab dengan GPU T4 (free tier). AMD Radeon tidak mendukung CUDA, sehingga local execution tidak feasible.

**2. Workflow**: Antigravity menulis kode → upload ke Colab → jalankan → download hasil.

**3. Prompt Kriteria 1**: Mengikuti ketentuan submission — prompt ditentukan berdasarkan gambar referensi di instruksi, menggunakan **seed=222** dan negative prompt persis seperti yang ditetapkan:
> `"photorealistic, realistic, photograph, 3d render, messy, blurry, low quality, bad art, ugly, sketch, grainy, unfinished, chromatic aberration"`

**4. Ngrok Token**: **Wajib untuk Kriteria 3**. Harus daftar gratis di [ngrok.com](https://ngrok.com) sebelum mengerjakan Streamlit.

**5. Urutan Pengerjaan**: **Pipeline dulu (Kriteria 1 & 2), baru Streamlit (Kriteria 3)**. Alasan:
- Logic Streamlit adalah versi ringkas dari eksperimen Pipeline — lebih mudah setelah konsepnya dipahami
- Gambar hasil Pipeline digunakan sebagai referensi untuk Kriteria 2

---

### 🔑 Prerequisites

#### A. Ngrok Token (untuk Kriteria 3 — Streamlit)
1. Kunjungi [ngrok.com](https://ngrok.com) → **Sign Up** dengan akun Google (gratis)
2. Setelah login → buka bagian **"Your Authtoken"** di dashboard
3. Copy token tersebut
4. Nanti diisi ke cell notebook: `auth_token = "TOKEN_KAMU_DISINI"`

> [!NOTE]
> Ngrok free tier: 1 active tunnel. Jika error "limit endpoint usage", jalankan cell `ngrok.kill()` yang sudah ada di template, lalu buat tunnel baru.

#### B. Google Colab Setup
1. Buka [colab.research.google.com](https://colab.research.google.com)
2. Upload file `.ipynb` → **Runtime** → **Change Runtime Type** → pilih **GPU (T4)**
3. Pastikan GPU aktif: `Runtime` → `Run all` atau cek `torch.cuda.is_available()`

---

## Proposed Changes

### NOTEBOOK 1: `Pipeline_submission_BFGAI_Muhammad Ikhlasul Amal Akbar.ipynb`

---

#### Section 1 — Preparing Dependencies

##### [MODIFY] Cell: `Preparing Dependancies`
Install semua library yang dibutuhkan di Colab:
```python
!pip install -q diffusers transformers accelerate
!pip install -q xformers  # opsional, memory efficiency
```
Verifikasi GPU:
```python
import torch
print(f"CUDA: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
```

---

#### Section 2 — Kriteria 1: Text-to-Image (Target: Advanced = 4 pts)

##### [MODIFY] Cell: `Load Base Pipeline Model`
```python
from diffusers import (
    StableDiffusionPipeline,
    EulerAncestralDiscreteScheduler,
    DPMSolverMultistepScheduler,
    DDIMScheduler,
)
import torch

device = "cuda"

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16,
).to(device)

pipe.enable_attention_slicing()  # hemat VRAM
```

##### [MODIFY] Cell: `Generate Image` — fungsi `generate_simple_image()`
```python
# Prompt & Negative Prompt (sesuai ketentuan)
negative_prompt = "photorealistic, realistic, photograph, 3d render, messy, blurry, low quality, bad art, ugly, sketch, grainy, unfinished, chromatic aberration"
prompt = "..."  # ditentukan saat trial di Colab, mendekati gambar referensi

def generate_simple_image(prompt, negative_prompt, seed):
    generator = torch.Generator("cuda").manual_seed(seed)
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        generator=generator,
    ).images[0]
    return image

# Panggil dengan seed=222 (wajib)
image_simple = generate_simple_image(prompt, negative_prompt, seed=222)
display(image_simple)
```

##### [MODIFY] Cell: `Generate Image with Hyperparameter Configuration` — fungsi `generate_advanced_image()`
```python
def generate_advanced_image(prompt, negative_prompt, seed, guidance_scale, num_inference_steps):
    generator = torch.Generator("cuda").manual_seed(seed)
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        generator=generator,
        guidance_scale=guidance_scale,
        num_inference_steps=num_inference_steps,
    ).images[0]
    return image

# Prompt SAMA dengan generate_simple_image, seed=222
image_advanced = generate_advanced_image(
    prompt, negative_prompt, seed=222,
    guidance_scale=7.5, num_inference_steps=30
)

# Tampilkan berdampingan
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
axes[0].imshow(image_simple); axes[0].set_title("Simple (default params)"); axes[0].axis("off")
axes[1].imshow(image_advanced); axes[1].set_title("Advanced (custom params)"); axes[1].axis("off")
plt.tight_layout(); plt.show()
```

##### [MODIFY] Cell: `Guidance Scale Comparison` *(Skilled requirement)*
- Generate dengan **3 nilai guidance scale**:
  - Rendah: `guidance_scale=3`
  - Default: `guidance_scale=7.5`
  - Tinggi: `guidance_scale=15`
- Tampilkan 3 gambar dalam grid 1×3
- **Isi markdown explanation** (wajib untuk Skilled):
  - Gambar Scale Rendah: deskripsikan karakteristik (detail, kesesuaian prompt, variasi)
  - Gambar Scale Tinggi: deskripsikan perbedaan vs scale rendah

##### [MODIFY] Cell: `Inference Steps Comparison` *(Skilled requirement)*
- Generate dengan **2 jumlah step**:
  - Rendah: `num_inference_steps=10` (rentang 5–15)
  - Tinggi: `num_inference_steps=50` (rentang 30–50)
- Tampilkan 2 gambar berdampingan
- **Isi markdown explanation** (wajib):
  - Step Rendah: noise/artefak, ketajaman
  - Step Tinggi: kehalusan, stabilitas visual

##### [MODIFY] Cell: `Batch Inference from One Prompt` *(Advanced requirement)*
```python
# Generate 4 gambar sekaligus
images = pipe(
    prompt=prompt,
    negative_prompt=negative_prompt,
    num_images_per_prompt=4,
    generator=torch.Generator("cuda").manual_seed(222),
    guidance_scale=7.5,
    num_inference_steps=30,
).images

# Tampilkan dalam grid 2×2
fig, axes = plt.subplots(2, 2, figsize=(12, 12))
for i, ax in enumerate(axes.flatten()):
    ax.imshow(images[i]); ax.set_title(f"Image {i+1}"); ax.axis("off")
plt.tight_layout(); plt.show()
```

##### [MODIFY] Cell: `Load Scheduler` *(Advanced requirement)*
```python
def load_scheduler(pipe, scheduler_name):
    if scheduler_name == "Euler A":
        pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
    elif scheduler_name == "DPM++":
        pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
    elif scheduler_name == "DDIM":
        pipe.scheduler = DDIMScheduler.from_config(pipe.scheduler.config)
    return pipe

# Generate 1 gambar per scheduler
scheduler_names = ["Euler A", "DPM++", "DDIM"]
scheduler_images = []
for name in scheduler_names:
    pipe = load_scheduler(pipe, name)
    img = generate_advanced_image(prompt, negative_prompt, seed=222, guidance_scale=7.5, num_inference_steps=30)
    scheduler_images.append((name, img))

# Tampilkan grid 1×3
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
for ax, (name, img) in zip(axes, scheduler_images):
    ax.imshow(img); ax.set_title(name); ax.axis("off")
plt.tight_layout(); plt.show()
```
- **Isi markdown explanation** untuk tiap scheduler (Euler A, DPM++, DDIM)

---

#### Section 3 — Kriteria 2: Image-to-Image (Target: Advanced = 4 pts)

##### [MODIFY] Cell: `Load Model Inpainting`
```python
from diffusers import StableDiffusionInpaintPipeline

pipe_inpaint = StableDiffusionInpaintPipeline.from_pretrained(
    "runwayml/stable-diffusion-inpainting",
    torch_dtype=torch.float16,
).to(device)

pipe_inpaint.enable_attention_slicing()
```

##### [MODIFY] Cell: `Manual Masking` *(Basic requirement)*
```python
from PIL import Image, ImageDraw

# Pakai gambar dari Kriteria 1
base_image = image_simple.resize((512, 512))

# Buat mask secara hardcode (trial & error koordinat)
mask = Image.new("RGB", base_image.size, "black")
draw = ImageDraw.Draw(mask)
draw.rectangle([x1, y1, x2, y2], fill="white")  # area broken satellite

# Tampilkan
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
axes[0].imshow(base_image); axes[0].set_title("Original"); axes[0].axis("off")
axes[1].imshow(mask); axes[1].set_title("Mask (white=edit)"); axes[1].axis("off")
plt.show()
```

##### [MODIFY] Cell: `Generate` (Inpainting Manual) *(Basic requirement)*
```python
def inpaint_engine(image, mask, prompt):
    generator = torch.Generator("cuda").manual_seed(9)  # seed=9 wajib
    result = pipe_inpaint(
        prompt=prompt,
        image=image,
        mask_image=mask,
        generator=generator,
    ).images[0]
    return result

inpaint_prompt = "a broken satellite floating in space"
result_inpaint = inpaint_engine(base_image, mask, inpaint_prompt)

# Tampilkan sebelum & sesudah
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
axes[0].imshow(base_image); axes[0].set_title("Before Inpainting"); axes[0].axis("off")
axes[1].imshow(result_inpaint); axes[1].set_title("After Inpainting"); axes[1].axis("off")
plt.show()
```

##### [MODIFY] Cell: `load Model Segmentation Untuk Masking` *(Skilled requirement)*
```python
from transformers import pipeline as hf_pipeline

segmentor = hf_pipeline(
    "image-segmentation",
    model="facebook/mask2former-swin-large-coco-panoptic",
    device=0,
)
```

##### [MODIFY] Cell: `Masking with Segmentation Model` *(Skilled requirement)*
- Jalankan segmentasi pada gambar → dapatkan segment masks
- Pilih segment tertentu (misalnya: "sky" atau background)
- Konversi output ke binary mask PIL Image (putih = area edit)

##### [MODIFY] Cell: `Generate` (Inpainting Automasking) *(Skilled requirement)*
- Panggil `inpaint_engine()` dengan mask dari segmentasi
- Tampilkan: original | auto-mask | hasil inpainting

##### [MODIFY] Cell: `Prepare the Canvas` *(Skilled requirement)*
```python
def prepare_outpainting(img, direction="right", expand=128):
    w, h = img.size
    if direction == "right":
        new_w, new_h = w + expand, h
        canvas = Image.new("RGB", (new_w, new_h), (0, 0, 0))
        canvas.paste(img, (0, 0))
        mask = Image.new("L", (new_w, new_h), 255)
        mask.paste(Image.new("L", (w, h), 0), (0, 0))
    # Bisa tambah arah lain
    return canvas, mask
```
- Lakukan pada **satu arah** (misal: kanan)
- Input: gambar hasil inpainting

##### [MODIFY] Cell: `Generate` (Outpainting Basic) *(Skilled requirement)*
- Panggil `inpaint_engine()` dengan canvas dan mask dari `prepare_outpainting()`
- Tampilkan original vs hasil outpainting

##### [MODIFY] Cell: `Prepare Canvas for Zoom Out` *(Advanced requirement)*
```python
from PIL import ImageFilter

def prepare_outpainting_zoomout(img, expand_pixels=128):
    w, h = img.size
    new_w = w + expand_pixels * 2
    new_h = h + expand_pixels * 2
    # Pastikan kelipatan 8
    new_w -= (new_w % 8)
    new_h -= (new_h % 8)

    # Blur background
    bg = img.resize((new_w, new_h), resample=Image.BICUBIC)
    bg = bg.filter(ImageFilter.GaussianBlur(radius=50))

    # Tempel gambar asli di tengah
    canvas = bg.copy()
    paste_x = (new_w - w) // 2
    paste_y = (new_h - h) // 2
    canvas.paste(img, (paste_x, paste_y))

    # Mask: putih di tepi (area baru), hitam di tengah (area asli)
    mask = Image.new("L", (new_w, new_h), 255)
    inner = Image.new("L", (w, h), 0)
    mask.paste(inner, (paste_x, paste_y))

    return canvas, mask
```

##### [MODIFY] Cell: `Generate` (Outpainting Zoom Out) *(Advanced requirement)*
- Panggil `inpaint_engine()` pada canvas zoom-out
- Tampilkan progression: original → zoomed out

##### [MODIFY] Cell: `Base + Refiner Image Generation` *(Advanced requirement)*
```python
from diffusers import StableDiffusionImg2ImgPipeline

# Reuse komponen dari pipe yang sudah ada (hemat VRAM)
pipe_img2img = StableDiffusionImg2ImgPipeline(**pipe.components).to(device)

# Stage 1 (Base) — hasilkan latent awal, berhenti di 80%
latent = pipe(
    prompt=prompt,
    negative_prompt=negative_prompt,
    output_type="latent",
    denoising_end=0.8,
    num_inference_steps=30,
    generator=torch.Generator("cuda").manual_seed(222),
).images

# Stage 2 (Refiner) — sempurnakan dari latent
refined = pipe_img2img(
    prompt=prompt,
    negative_prompt=negative_prompt,
    image=latent,
    strength=0.2,      # ekuivalen denoising_start=0.8
    num_inference_steps=30,
    generator=torch.Generator("cuda").manual_seed(222),
).images[0]

# Tampilkan Base vs Refined
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
axes[0].imshow(image_simple); axes[0].set_title("Base (tanpa Refiner)"); axes[0].axis("off")
axes[1].imshow(refined); axes[1].set_title("Refined (Two-Stage)"); axes[1].axis("off")
plt.show()
```

---

### NOTEBOOK 2: `Streamlit_submission_BFGAI_Muhammad Ikhlasul Amal Akbar.ipynb`

---

#### Section: `Prepare Dependencies`
Cell sudah ada di template (pyngrok, streamlit, diffusers, dll.) — jalankan saja.

---

#### Section: logic.py (Basic) — `generate_image()` *(Basic requirement)*

##### [MODIFY] Cell: Basic `generate_image()`
Isi bagian `________` di template:
```python
# Setup Generator (Seed)
generator = torch.Generator("cuda" if torch.cuda.is_available() else "cpu").manual_seed(seed)

# Generate gambar standard
image = pipe(
    prompt=prompt,
    negative_prompt=neg_prompt,
    num_inference_steps=steps,
    guidance_scale=cfg,
    generator=generator,
).images[0]
```

---

#### Section: logic.py (Skilled) *(Skilled requirement)*

##### [MODIFY] Cell: `flush_memory()`, `set_scheduler()`, `generate_image()` (Skilled)
Isi semua `________`:
```python
# flush_memory()
gc.collect()
torch.cuda.empty_cache()

# set_scheduler() — setiap kondisi if/elif
pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)  # Euler A
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)      # DPM++
pipe.scheduler = DDIMScheduler.from_config(pipe.scheduler.config)                    # DDIM

# generate_image() Skilled — set scheduler + batch
pipe = set_scheduler(pipe, scheduler_name)
generator = torch.Generator("cuda" if torch.cuda.is_available() else "cpu").manual_seed(seed)
result = pipe(
    prompt=prompt,
    negative_prompt=neg_prompt,
    num_inference_steps=steps,
    guidance_scale=cfg,
    generator=generator,
    num_images_per_prompt=num_images,
).images
```

---

#### Section: logic.py (Advanced) *(Advanced requirement)*

##### [MODIFY] Cell: `run_inpainting()` dan `prepare_outpainting()`
Isi semua `________`:
```python
# run_inpainting()
result = pipe(
    prompt=prompt,
    image=image,
    mask_image=mask,
    strength=strength,
).images[0]

# prepare_outpainting()
w, h = image.size
new_w = w + expand_pixels * 2
new_h = h + expand_pixels * 2

new_w -= (new_w % 8)
new_h -= (new_h % 8)

# mask.paste
mask.paste(inner_box, (paste_x, paste_y))
```

---

#### Section: Ngrok & Deployment

##### [MODIFY] Cell: Authentication Token
```python
auth_token = "TOKEN_NGROK_KAMU"  # ← isi dengan token dari ngrok.com
ngrok.set_auth_token(auth_token)
subprocess.Popen(["streamlit", "run", "app.py"])
```
- Jalankan cell berikutnya untuk mendapatkan public URL
- Buka URL tersebut di browser untuk demo Streamlit

---

### File Tambahan

#### [NEW] `requirements.txt`
Dibuat setelah semua selesai di Colab:
```python
!pip freeze > requirements.txt
```
Atau buat manual:
```
torch
diffusers>=0.21.0
transformers>=4.35.0
accelerate
streamlit>=1.28.0
streamlit-drawable-canvas==0.8.0
pyngrok
pillow
numpy
matplotlib
```

#### [NEW] `video_demo_aplikasi_BFGAI.mp4`
- Screen record URL Ngrok di browser (1–5 menit)
- Tunjukkan semua fitur: Generate tab → batch → scheduler → Edit tab → Inpainting → Outpainting
- Gunakan **Windows Xbox Game Bar** (Win+G → Record) atau OBS Studio
- Format: `.mp4`

---

## Verification Plan

### Checklist Kriteria 1 — Text-to-Image
| Requirement | Level | Status |
|---|---|---|
| `generate_simple_image(prompt, negative_prompt, seed)` | Basic | ⬜ |
| `generate_advanced_image(prompt, negative_prompt, seed, guidance_scale, num_inference_steps)` | Basic | ⬜ |
| Kedua fungsi pakai **prompt sama**, seed=222 | Basic | ⬜ |
| Eksperimen Guidance Scale (rendah vs tinggi) + penjelasan di markdown | Skilled | ⬜ |
| Eksperimen Inference Steps (5-15 vs 30-50) + penjelasan di markdown | Skilled | ⬜ |
| Batch inference 4 gambar dalam grid 2×2 | Advanced | ⬜ |
| Fungsi `load_scheduler(pipe, scheduler_name)` dengan Euler A, DPM++, DDIM | Advanced | ⬜ |
| Penjelasan perbandingan 3 scheduler di markdown | Advanced | ⬜ |

### Checklist Kriteria 2 — Image-to-Image
| Requirement | Level | Status |
|---|---|---|
| Fungsi `inpaint_engine(image, mask, prompt)` dengan model SD-inpainting | Basic | ⬜ |
| Manual masking hardcode (trial & error koordinat), seed=9 | Basic | ⬜ |
| Hasil mendekati gambar broken satellite target | Basic | ⬜ |
| Auto-masking dengan model segmentasi | Skilled | ⬜ |
| Fungsi `prepare_outpainting()` satu arah | Skilled | ⬜ |
| Outpainting pada gambar hasil inpainting | Skilled | ⬜ |
| Zoom Out (expand semua sisi sekaligus) | Advanced | ⬜ |
| Two-Stage Refiner Pattern (Base latent + Img2Img) | Advanced | ⬜ |

### Checklist Kriteria 3 — Streamlit Interface
| Requirement | Level | Status |
|---|---|---|
| Text input prompt + negative prompt | Basic | ⬜ |
| Slider guidance_scale + num_inference_steps | Basic | ⬜ |
| Tombol Generate | Basic | ⬜ |
| Gambar ditampilkan setelah generate | Basic | ⬜ |
| Video demo .mp4 (1-5 menit) | Basic | ⬜ |
| Slider num_images + batch grid 2×2 | Skilled | ⬜ |
| Dropdown scheduler (Euler A, DPM++, DDIM) | Skilled | ⬜ |
| Tombol "Clear Memory" | Skilled | ⬜ |
| Tab Edit (Inpainting + Outpainting) | Advanced | ⬜ |
| streamlit-drawable-canvas untuk draw mask | Advanced | ⬜ |

### Checklist Format Submission
| Requirement | Status |
|---|---|
| `Pipeline_submission_BFGAI_Muhammad Ikhlasul Amal Akbar.ipynb` (output terekam) | ⬜ |
| `Streamlit_submission_BFGAI_Muhammad Ikhlasul Amal Akbar.ipynb` (output terekam) | ⬜ |
| `video_demo_aplikasi_BFGAI.mp4` | ⬜ |
| `requirements.txt` | ⬜ |
| Semua dikemas dalam 1 folder → `.zip` | ⬜ |

### Automated Tests
- Jalankan semua sel notebook di Colab tanpa error (Runtime → Run all)
- Pastikan semua output gambar terlihat di setiap sel
- Verifikasi `torch.cuda.is_available()` = True sebelum mulai

### Manual Verification
- Buka public URL dari Ngrok di browser
- Test Generate tab: prompt → Generate → gambar muncul
- Test batch: num_images=4 → grid 2×2 tampil
- Test scheduler dropdown: ganti → generate ulang
- Test tombol "Flush RAM": tidak error
- Test Edit tab: draw mask → Inpainting berhasil
- Test Outpainting (Zoom Out): expand → konten baru muncul di tepi
- Screen record semua proses → simpan `.mp4`
