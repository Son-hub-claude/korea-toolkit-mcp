# packages: opencv-python-headless numpy
# task: detect shapes in an image with OpenCV
import cv2
import numpy as np

img = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.rectangle(img, (50, 50), (200, 180), (255, 255, 255), -1)
cv2.circle(img, (400, 150), 80, (0, 255, 0), -1)
pts = np.array([[150, 350], [250, 220], [350, 350]], dtype=np.int32)
cv2.fillPoly(img, [pts], (0, 0, 255))

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
_, thresh = cv2.threshold(blur, 30, 255, cv2.THRESH_BINARY)
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
    approx = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
    x, y, w, h = cv2.boundingRect(c)
    name = {3: "triangle", 4: "rectangle"}.get(len(approx), "circle")
    cv2.drawContours(img, [approx], -1, (0, 255, 255), 2)
    cv2.putText(img, name, (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    print(name, "area", cv2.contourArea(c), "box", (x, y, w, h))

edges = cv2.Canny(gray, 50, 150)
cv2.imwrite("shapes.png", img)
cv2.imwrite("edges.png", edges)
small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
print(small.shape, len(contours), "shapes found")
