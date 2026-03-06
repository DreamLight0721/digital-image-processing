import cv2
import numpy as np
import os

# 中文路径解决方案
def imread_chinese(path):
    with open(path, 'rb') as f:
        img_array = np.frombuffer(f.read(), np.uint8)
    return cv2.imdecode(img_array, cv2.IMREAD_COLOR)

# 配置路径
image_path = r"E:\桌面\学校文件\数字图像处理\meow.jpg"

print(f"OpenCV 版本: {cv2.__version__}")
print(f"检查文件: {os.path.exists(image_path)}")

# 读取并显示
image = imread_chinese(image_path)

if image is not None:
    print(f"图像尺寸: {image.shape}")
    cv2.imshow("图片", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    print("完成！")
else:
    print("加载失败")