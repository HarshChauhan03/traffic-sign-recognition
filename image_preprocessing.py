import cv2

# Load Traffic Sign Image
image = cv2.imread("traffic_sign.jpg")

# Resize Image
image = cv2.resize(image, (64, 64))

print("Image Shape:", image.shape)
print("Traffic Sign Image Preprocessing Completed")