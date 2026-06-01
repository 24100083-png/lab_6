import cv2
import matplotlib.pyplot as plt

# Đọc ảnh
img1 = cv2.imread("anh(1).png", cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread("anh(2).png", cv2.IMREAD_GRAYSCALE)

# Hiển thị dữ liệu thô
print("Dữ liệu ảnh 1:")
print(img1)

print("\nDữ liệu ảnh 2:")
print(img2)

# Tính Histogram
hist1 = cv2.calcHist([img1], [0], None, [256], [0, 256])
hist2 = cv2.calcHist([img2], [0], None, [256], [0, 256])

# Hiển thị ảnh
cv2.imshow("Anh 1", img1)
cv2.imshow("Anh 2", img2)

# Vẽ Histogram
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.plot(hist1)
plt.title("Histogram Anh 1")
plt.xlabel("Muc xam")
plt.ylabel("So pixel")

plt.subplot(1,2,2)
plt.plot(hist2)
plt.title("Histogram Anh 2")
plt.xlabel("Muc xam")
plt.ylabel("So pixel")

plt.tight_layout()
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()