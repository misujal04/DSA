
import cv2
import numpy as np
import imageio.v2 as imageio
from PIL import Image
from rembg import remove

# Step 1: Open original image
img = Image.open("sunset.jpg").convert("RGB")

# Step 2: Remove background from the girl
girl = remove(img).convert("RGBA")

# Step 3: Convert images into arrays
girl_array = np.array(girl)
background = np.array(img)

# Step 4: Create mask of the girl
alpha = girl_array[:, :, 3]

mask = np.where(alpha > 10, 255, 0).astype(np.uint8)

# Expand mask slightly
kernel = np.ones((5, 5), np.uint8)
mask = cv2.dilate(mask, kernel, iterations=2)

# Step 5: Remove girl from original background
clean_background = cv2.inpaint(
    cv2.cvtColor(background, cv2.COLOR_RGB2BGR),
    mask,
    7,
    cv2.INPAINT_TELEA
)

clean_background = cv2.cvtColor(
    clean_background, cv2.COLOR_BGR2RGB
)

# Step 6: Find center of girl
height, width = alpha.shape

ys, xs = np.where(alpha > 10)

center_x = int((xs.min() + xs.max()) / 2)
center_y = int((ys.min() + ys.max()) / 2)

frames = []

# Step 7: Create natural swaying movement
for angle in [0, 0.4, 0.8, 0.4, 0, -0.4, -0.8, -0.4]:

    # Rotate girl slightly
    matrix = cv2.getRotationMatrix2D(
        (center_x, center_y), angle, 1
    )

    # Add tiny vertical movement
    matrix[1, 2] += np.sin(np.radians(angle * 3)) * 2

    moved_girl = cv2.warpAffine(
        girl_array,
        matrix,
        (width, height),
        flags=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=(0, 0, 0, 0)
    )

    # Extract transparency
    girl_rgb = moved_girl[:, :, :3]
    girl_alpha = moved_girl[:, :, 3:4] / 255.0

    # Combine girl and background
    result = (
        girl_rgb * girl_alpha +
        clean_background * (1 - girl_alpha)
    )

    frames.append(result.astype(np.uint8))

# Step 8: Save animation
imageio.mimsave(
    "girl_animation.gif",
    frames,
    duration=0.12,
    loop=0
)

print("Animation created successfully!")
