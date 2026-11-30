import os
from pathlib import Path


def main():
    # 遍历目标目录
    ROOT = Path(__file__).parent
    md_files = []

    for dirpath, dirnames, filenames in os.walk(ROOT):
        # 原地过滤隐藏目录（.git / .trae 等）
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]

        for fname in filenames:
            if fname.lower().endswith(".md"):
                full = os.path.join(dirpath, fname)
                md_files.append(full)

    print(f"找到 {len(md_files)} 个 .md 文件：\n")

    # 逐文件读标题行（以 # 开头的第一行）
    for path in md_files:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("#"):
                    # 数 # 的数量 = 层级
                    level = len(line) - len(line.lstrip("#"))
                    # 清掉前后空格
                    title = line.lstrip("#").strip()
                    print(f"[{path}]  level={level}  title={title}")
                    break  # 只取第一个标题


if __name__ == "__main__":
    main()
