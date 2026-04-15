import os
import shutil
import time
import random

BASE_FOLDER = "data/images"
DEST_FOLDER = "data/images_sim"

os.makedirs(DEST_FOLDER, exist_ok=True)

# ✅ PERFECT BALANCE
folder_map = {
    "normal": "normal",
    "warning": "rust",
    "failure": "crack"
}


# -------- GET IMAGES --------
def get_images(folder):

    folder_path = os.path.join(BASE_FOLDER, folder)

    if not os.path.exists(folder_path):
        return []

    images = []

    for file in os.listdir(folder_path):
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            images.append(os.path.join(folder_path, file))

    return images


# -------- MAIN FUNCTION --------
def simulate_image(mode="cycle"):

    modes = ["normal", "warning", "failure"]

    # 🎯 Balanced cycling instead of random
    if not hasattr(simulate_image, "index"):
        simulate_image.index = 0

    if mode == "cycle":
        mode = modes[simulate_image.index % 3]
        simulate_image.index += 1
    else:
        mode = random.choice(modes)

    folder = folder_map[mode]

    images = get_images(folder)

    if not images:
        print(f"No images found in {folder}")
        return None

    # Pick image
    img_path = random.choice(images)

    base_name = os.path.basename(img_path)
    timestamp = str(int(time.time()))

    new_name = f"{mode}_{timestamp}{os.path.splitext(base_name)[1]}"
    dest_path = os.path.join(DEST_FOLDER, new_name)

    shutil.copy(img_path, dest_path)

    print(f"📸 [{mode.upper()}] Image simulated:", dest_path)

    return dest_path


# -------- AUTO RUN --------
if __name__ == "__main__":

    print("🚀 Balanced Image Simulator Started...")

    while True:

        simulate_image("cycle")   # 🔥 Balanced mode

        time.sleep(5)