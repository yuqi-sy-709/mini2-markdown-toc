import os
import sys
from pathlib import Path

def main():
    if len(sys.argv)>1:
        ROOT=Path(sys.argv[1])
        if not ROOT.exists():
            print(f"目录不存在: {ROOT}")
            return
        if not ROOT.is_dir():
            print(f"不是目录: {ROOT}")
            return
    else:
        ROOT=Path(__file__).parent
    entries=[]
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:]=[d for d in dirnames if not d.startswith(".")]
        for fname in filenames:
            if fname=="TOC.md":
                continue
            if not fname.lower().endswith(".md"):
                continue
            full=os.path.join(dirpath, fname)
            rel=os.path.relpath(full, ROOT)
            with open(full, "r", encoding="utf-8") as f:
                in_code = False
                for line in f:
                    if line.strip().startswith("```"):
                        in_code = not in_code
                        continue
                    if in_code:
                        continue
                    if line.startswith("#"):
                        level=len(line) - len(line.lstrip("#"))
                        title=line.lstrip("# ").strip()
                        if title: 
                            entries.append((rel, level, title))
    print(f"共抓到 {len(entries)} 条标题")

    # 构造 TOC 行
    out_lines = []
    out_lines.append("# 目录\n")
    if not entries:
        out_lines.append("（未找到任何标题）\n")
    for rel, level, title in entries:
        anchor = title.lower().replace(" ", "-")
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
