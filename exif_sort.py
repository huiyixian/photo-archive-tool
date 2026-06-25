import os
import shutil
from PIL import Image
import piexif
from datetime import datetime

def write_log(msg, log_path="log.txt"):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg)

def get_exif_date(img_path):
    try:
        img = Image.open(img_path)
        exif_dict = piexif.load(img.info.get('exif', b''))
        if exif_dict and 'Exif' in exif_dict:
            date_tag = piexif.ExifIFD.DateTimeOriginal
            if date_tag in exif_dict['Exif']:
                date_str = exif_dict['Exif'][date_tag].decode('utf-8')
                dt = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                return dt.strftime('%Y-%m')
    except Exception:
        pass
    return None

def run_exif_sort(source_root):
    output_dir = os.path.join(os.getcwd(), "output", "time_sort")
    os.makedirs(output_dir, exist_ok=True)
    for root, _, files in os.walk(source_root):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                img_path = os.path.join(root, file)
                date_folder = get_exif_date(img_path) or "未知日期"
                target_path = os.path.join(output_dir, date_folder)
                os.makedirs(target_path, exist_ok=True)
                dst = os.path.join(target_path, file)
                shutil.copy2(img_path, dst)
                write_log(f"{file} → {date_folder}")
    write_log("✅ EXIF 时间分类完成")

if __name__ == "__main__":
    print("请输入照片文件夹路径：")
    src = input().strip()
    run_exif_sort(src)
