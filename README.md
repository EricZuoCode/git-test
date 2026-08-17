# ceshi

一个用于 Git 内容测试任务的 Python 示例项目。

## 项目简介

该项目主要用于测试 Git 相关操作，包含一个简单的 Python 模块与入口程序，用于验证代码提交、分支管理、合并等 Git 工作流。

## 项目结构

```
ceshi/
├── main.py            # 程序入口
├── ceshi.py           # 核心模块（ceshi 函数）
├── Git学习笔记.md      # Git 学习笔记
├── pyproject.toml     # 项目配置文件
├── .python-version    # Python 版本声明
├── .gitignore         # Git 忽略规则
└── README.md          # 项目说明文档
```

## 环境要求

- Python >= 3.12

## 快速开始

### 1. 运行入口程序

```bash
python main.py
```

输出结果：

```
Hello from ceshi!
```

### 2. 作为模块使用

```python
import ceshi

ceshi.ceshi()
```

## 模块说明

### `ceshi.ceshi()`

打印一条问候信息：

```python
def ceshi():
    print("Hello from ceshi!")
```

## Git 笔记（git notes）

Git 笔记（`git notes`）用于在不修改提交记录（commit）本身的情况下，为某个提交附加额外的说明信息。笔记存储于独立的引用 `refs/notes/commits` 中，因此不会改变原有的提交哈希，适合用于代码审查批注、缺陷跟踪链接等场景。

### 添加笔记

```bash
git notes add -m "这是一个测试提交的备注" <commit-hash>
```

### 查看笔记

```bash
git notes show <commit-hash>
```

### 查看所有提交及对应笔记

```bash
git log --show-notes
```

### 列出所有笔记

```bash
git notes list
```

### 删除笔记

```bash
git notes remove <commit-hash>
```

### 推送与拉取笔记

笔记默认不会被 `push` 和 `fetch` 同步，需要显式指定：

```bash
git push origin refs/notes/commits
git fetch origin refs/notes/commits:refs/notes/commits
```

## 开发说明

该项目仅用于 Git 内容测试，依赖为空，无第三方库依赖。可直接克隆后运行。
