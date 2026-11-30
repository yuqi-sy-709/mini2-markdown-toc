import os
from pathlib import Path


def main():
    ROOT = Path(__file__).parent
    entries = []  # 存 (文件相对路径, level, title)

    for dirpath, dirnames, filenames in os.walk(ROOT):
        # 原地过滤隐藏目录
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]

        for fname in filenames:
            if not fname.lower().endswith(".md"):
                continue
            full = os.path.join(dirpath, fname)
            rel = os.path.relpath(full, ROOT)

            with open(full, "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("#"):
                        level = len(line) - len(line.lstrip("#"))
                        # 清标题：lstrip('# ') 移除所有 # 和前置空格，strip() 去前后空白
                        title = line.lstrip("# ").strip()
                        if title:  # 跳过空标题如 "# "
                            entries.append((rel, level, title))

    print(f"共抓到 {len(entries)} 条标题")

    # 构造 TOC 行
    out_lines = []
    out_lines.append("# 目录\n")

    for rel, level, title in entries:
        # 锚点：标题小写 + 空格换短横
        anchor = title.lower().replace(" ", "-")
        # 缩进：level-1 级 × 2 空格
        indent = "  " * (level - 1)
        out_lines.append(f"{indent}- [{title}]({rel}#{anchor})\n")

    out_lines.append("\n")

    # 写出 TOC.md
    target = ROOT / "TOC.md"
    with open(target, "w", encoding="utf-8") as f:
        f.writelines(out_lines)

    print(f"已生成 {target}")


if __name__ == "__main__":
    main()
