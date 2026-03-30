import os

def show_stats(folder):
    total_files = 0
    total_size = 0

    for root, dirs, files in os.walk(folder):
        total_files += len(files)

        for file in files:
            path = os.path.join(root, file)
            total_size += os.path.getsize(path)

    print(f"文件总数: {total_files}")
    print(f"总大小: {total_size / 1024:.2f} KB")