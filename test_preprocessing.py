import cv2
from modules.preprocessing import preprocess_image

# Path to test image
image_path = "sample_docs/test.jpg"

# Process image
processed = preprocess_image(image_path)

# Display processed image
cv2.imshow("Processed Image", processed)
cv2.waitKey(0)
cv2.destroyAllWindows()