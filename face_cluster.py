import os
import shutil
import face_recognition
from PIL import Image

def write_log(msg, log_path="log.txt"):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg)

def run_face_cluster(source_root):
    input_dir = os.path.join(source_root, "output", "time_sort")
    output_dir = os.path.join(os.getcwd(), "output", "face_sort")
    os.makedirs(output_dir, exist_ok=True)

    known_encodings = []
    face_folder_index = 0

    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                img_path = os.path.join(root, file)
                try:
                    image = face_recognition.load_image_file(img_path)
                    face_encs = face_recognition.face_encodings(image)
                    if len(face_encs) == 0:
                        target_path = os.path.join(output_dir, "无人脸")
                        os.makedirs(target_path, exist_ok=True)
                        dst = os.path.join(target_path, file)
                        shutil.copy2(img_path, dst)
                        write_log(f"{file} 未检测到人脸，移入无人脸文件夹")
                        continue

                    match_idx = -1
                    for idx, known_enc in enumerate(known_encodings):
                        match = face_recognition.compare_faces([known_enc], face_encs[0], tolerance=0.6)[0]
                        if match:
                            match_idx = idx
                            break
                    
                    if match_idx == -1:
                        known_encodings.append(face_encs[0])
                        match_idx = face_folder_index
                        face_folder_index += 1
                    
                    target_path = os.path.join(output_dir, f"face{match_idx}")
                    os.makedirs(target_path, exist_ok=True)
                    dst = os.path.join(target_path, file)
                    shutil.copy2(img_path, dst)
                    write_log(f"{file} 归类至 face{match_idx}")
                except Exception as e:
                    write_log(f"处理失败 {file}: {str(e)}")
    write_log("==== 人脸聚类全部执行完成 ====\n")

if __name__ == "__main__":
    print("请粘贴EXIF分类后的根文件夹路径：")
    src = input()
    run_face_cluster(src)