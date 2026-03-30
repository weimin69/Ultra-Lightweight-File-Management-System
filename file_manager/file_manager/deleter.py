import os

def delete_file(folder, filename):
    target = os.path.join(folder, filename)

    if os.path.exists(target):
        os.remove(target)
        print("删除成功")
    else:
        print("文件不存在")