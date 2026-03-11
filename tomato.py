import cv2
import numpy as np
from sklearn.cluster import KMeans

# -------- Tomato ripeness detection based on dominant color --------
def detect_ripeness_tomato(dominant_color):
    r, g, b = dominant_color
    ripeness = "Unknown"

    if r < 100 and g > 100:  # Green dominant
        ripeness = "Unripe"
    elif r > 100 and r < 200 and g > 50:  # Orange/Yellow
        ripeness = "Ripening"
    elif r > 180 and g < 100:  # Red dominant
        ripeness = "Ripe"
    elif r < 100 and g < 100 and b < 50:  # Dark/Brownish
        ripeness = "Overripe"
    
    return ripeness

# -------- Get dominant color using K-Means --------
def get_dominant_color(frame, k=3):
    img_resized = cv2.resize(frame, (200, 200))  # smaller for speed
    pixels = img_resized.reshape(-1, 3)
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(pixels)
    labels, counts = np.unique(kmeans.labels_, return_counts=True)
    dominant = kmeans.cluster_centers_[np.argmax(counts)]
    return dominant

# -------- Main Real-Time Loop --------
cap = cv2.VideoCapture(0)  # 0 = default webcam

if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to RGB for K-Means
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    dominant_color = get_dominant_color(frame_rgb, k=3)
    ripeness = detect_ripeness_tomato(dominant_color)

    # Display ripeness on the frame
    cv2.putText(frame, f"Ripeness: {ripeness}", (30, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    
    # Show a small rectangle of dominant color
    color_patch = np.ones((50, 50, 3), dtype=np.uint8) * dominant_color.astype(np.uint8)
    color_patch_bgr = cv2.cvtColor(color_patch, cv2.COLOR_RGB2BGR)
    frame[10:60, 300:350] = color_patch_bgr

    cv2.imshow("Tomato Ripeness Detection", frame)

    # Press Esc to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
 for Ripened tomoto or not
