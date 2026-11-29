import cv2
import matplotlib.pyplot as plt

img = cv2.imread("image.jpg")          # загрузка из файла
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis("off")                        # убрать оси
plt.show()

print(img.shape)                 # форма
print(img.dtype)                 # тип данных
print(img.shape[2])              # количество каналов
print(img.min(), img.max())      # минимальное и максимальное значение


r = img_rgb[:, :, 0]   # красный канал
g = img_rgb[:, :, 1]   # зелёный канал
b = img_rgb[:, :, 2]   # синий канал

inverted = 255 - img

plt.imshow(cv2.cvtColor(inverted, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.show()


h, w = img.shape[:2]
top = h//4
bottom = h//4
left= w//4
right = w//4

cropped = img[top:bottom, left:right]
plt.imshow(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.show()

print(cropped.shape)


small_img = img[::2, ::2]
plt.imshow(small_img)
plt.show()



gray = (0.299 * img[:, :, 0] + 0.587 * img[:, :, 1] + 0.114 * img[:, :, 2]).astype(np.uint8)
plt.imshow(gray)
plt.show()