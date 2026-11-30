# Mini-2 Markdown 目录生成器

## 功能

递归扫描指定目录下所有 `.md` 文件，提取每个文件中第一个标题（以 `#` 开头的行），按标题层级自动缩进，生成可点击跳转的目录文件 `TOC.md`。

- 自动过滤 `.git`、`.trae` 等隐藏目录，不污染扫描结果
- 标题清理：自动去除前置 `#` 和前后空格
- 锚点生成：标题小写 + 空格替换为短横线（GitHub 风格）
- 支持多级标题（`#` / `##` / `###` ...），层级缩进自动计算

### 使用方法

```bash
# 在项目根目录直接运行，默认扫描当前目录
python generate_toc.py
```

### 命令行参数

当前版本无命令行参数，扫描目标固定为脚本所在目录。后续可扩展支持 `--root` 指定扫描路径。

## 安装与运行

Python 3.6+，无第三方依赖。克隆后直接运行即可：

```bash
git clone https://github.com/yuqi-sy-709/mini2-markdown-toc.git
cd mini2-markdown-toc
python generate_toc.py
```

## 目录结构

```
mini2-markdown-toc/
├── generate_toc.py   # 主脚本
├── README.md         # 本说明文件
└── TOC.md            # 运行后自动生成的目录文件（.gitignore 中可忽略）
```

### 项目文件

| 文件 | 作用 |
| --- | --- |
| `generate_toc.py` | 主程序，遍历目录 + 提取标题 + 写出 TOC |
| `README.md` | 项目说明 |
| `TOC.md` | 运行产物，每次运行会被覆盖 |

### 依赖

- Python 标准库：`os`、`pathlib`
- 无第三方包

## 我踩过的坑

### 坑 1

### 坑 2

### 坑 3
