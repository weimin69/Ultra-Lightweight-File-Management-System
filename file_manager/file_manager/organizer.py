import os
import shutil

def organize_files(folder):
    if not os.path.exists(folder):
        print("路径不存在")
        return

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):
            ext = file.split('.')[-1]

            target_dir = os.path.join(folder, ext)

            if not os.path.exists(target_dir):
                os.makedirs(target_dir)

            shutil.move(file_path, os.path.join(target_dir, file))

    print("分类完成")