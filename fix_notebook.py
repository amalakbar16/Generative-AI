import json

file_path = "c:/laragon/www/Generative AI/Pipeline_submission_BFGAI_Muhammad Ikhlasul Amal Akbar.ipynb"

with open(file_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        source = cell.get("source", [])
        for i, line in enumerate(source):
            # Target 1
            if 'negative_prompt = "photorealistic, realistic, photograph, 3d render, messy, blurry, low quality, bad art, ugly, sketch, grainy, unfinished, chromatic aberration"\\n' in line:
                source[i] = 'negative_prompt = "messy, blurry, low quality, bad anatomy, worst quality, deformed, sketch, grainy, unfinished, chromatic aberration"\\n'
            elif '# Prompt disesuaikan untuk mendekati gaya ilustrasi/anime berdasarkan gambar referensi\\n' in line:
                source[i] = '# Prompt disesuaikan dengan instruksi submission: Astronaut di bulan dengan planet bumi di latar belakang\\n'
            elif 'prompt = "A beautiful anime-style illustration of a sci-fi landscape, glowing neon lights, floating structures, highly detailed, vibrant colors"\\n' in line:
                source[i] = 'prompt = "An astronaut standing on the moon, planet Earth visible in the background, dramatic cinematic lighting, highly detailed photorealistic style, 8k resolution"\\n'
            
            # Target 2
            elif 'inpaint_prompt = "a highly detailed broken satellite floating in space, realistic, metallic, 8k resolution"\\n' in line:
                source[i] = 'inpaint_prompt = "a highly detailed broken satellite resting on the moon surface next to the astronaut, realistic, metallic, 8k resolution"\\n'
            
            # Target 3
            elif 'outpaint_prompt = "A beautiful extension of the sci-fi landscape, glowing lights, highly detailed, vibrant colors, panoramic view"\\n' in line:
                source[i] = 'outpaint_prompt = "A beautiful extension of the moon landscape, starry space, highly detailed, realistic, panoramic view"\\n'
                
            # Target 4
            elif 'zoomout_prompt = "A beautiful extension of the sci-fi landscape, glowing lights, highly detailed, vibrant colors, zooming out, expansive surroundings"\\n' in line:
                source[i] = 'zoomout_prompt = "A beautiful extension of the moon landscape, expansive starry space, highly detailed, realistic, zooming out, expansive surroundings"\\n'
                
        cell["source"] = source

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=2)
    
print("Updated Pipeline notebook successfully.")
