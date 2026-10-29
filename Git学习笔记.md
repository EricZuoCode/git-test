# Git 学习笔记

> **版本控制工具 Git 从入门到进阶的完整学习笔记**
>
> - 适用对象：Git 零基础新人
> - 学习路径：安装配置 → 基础操作 → 分支管理 → GitHub 协作 → 撤销回退 → 高级技巧
> - 配套平台：GitHub（全球最大的代码托管平台）
> - 文档版本：v1.1
> - 最后更新：2026-10-29

---

## 目录

- [第一章 Git 简介](#第一章-git-简介)
  - [1.1 什么是 Git](#11-什么是-git)
  - [1.2 为什么要用 Git](#12-为什么要用-git)
  - [1.3 Git 与 GitHub 的区别](#13-git-与-github-的区别)
  - [1.4 Git 三大区域与工作流程](#14-git-三大区域与工作流程)
- [第二章 安装与配置](#第二章-安装与配置)
  - [2.1 Windows 安装](#21-windows-安装)
  - [2.2 macOS 安装](#22-macos-安装)
  - [2.3 Linux 安装](#23-linux-安装)
  - [2.4 验证安装](#24-验证安装)
  - [2.5 首次配置（用户名与邮箱）](#25-首次配置用户名与邮箱)
  - [2.6 配置 SSH 密钥连接 GitHub](#26-配置-ssh-密钥连接-github)
- [第三章 本地仓库基础操作](#第三章-本地仓库基础操作)
  - [3.1 初始化仓库 git init](#31-初始化仓库-git-init)
  - [3.2 克隆远程仓库 git clone](#32-克隆远程仓库-git-clone)
  - [3.3 查看状态 git status](#33-查看状态-git-status)
  - [3.4 添加文件到暂存区 git add](#34-添加文件到暂存区-git-add)
  - [3.5 提交更改 git commit](#35-提交更改-git-commit)
  - [3.6 查看提交历史 git log](#36-查看提交历史-git-log)
  - [3.7 查看文件差异 git diff](#37-查看文件差异-git-diff)
  - [3.8 忽略文件 .gitignore](#38-忽略文件-gitignore)
- [第四章 分支管理](#第四章-分支管理)
  - [4.1 分支的概念](#41-分支的概念)
  - [4.2 创建与切换分支](#42-创建与切换分支)
  - [4.3 合并分支 git merge](#43-合并分支-git-merge)
  - [4.4 解决合并冲突](#44-解决合并冲突)
  - [4.5 删除分支](#45-删除分支)
  - [4.6 分支命名规范](#46-分支命名规范)
- [第五章 远程仓库与 GitHub 协作](#第五章-远程仓库与-github-协作)
  - [5.1 关联远程仓库](#51-关联远程仓库)
  - [5.2 推送代码 git push](#52-推送代码-git-push)
  - [5.3 拉取代码 git pull 与 git fetch](#53-拉取代码-git-pull-与-git-fetch)
  - [5.4 GitHub 工作流程（Fork + Pull Request）](#54-github-工作流程fork--pull-request)
  - [5.5 GitHub 常用页面与操作](#55-github-常用页面与操作)
- [第六章 撤销与回退](#第六章-撤销与回退)
  - [6.1 撤销工作区修改](#61-撤销工作区修改)
  - [6.2 撤销暂存区操作](#62-撤销暂存区操作)
  - [6.3 撤销提交 git reset 与 git revert](#63-撤销提交-git-reset-与-git-revert)
  - [6.4 临时保存 git stash](#64-临时保存-git-stash)
  - [6.5 找回丢失的提交 git reflog](#65-找回丢失的提交-git-reflog)
- [第七章 标签 Tag](#第七章-标签-tag)
  - [7.1 创建标签](#71-创建标签)
  - [7.2 推送与删除标签](#72-推送与删除标签)
- [第八章 高级操作](#第八章-高级操作)
  - [8.1 变基 git rebase](#81-变基-git-rebase)
  - [8.2 挑选提交 git cherry-pick](#82-挑选提交-git-cherry-pick)
  - [8.3 修改最近一次提交 git commit --amend](#83-修改最近一次提交-git-commit---amend)
  - [8.4 交互式变基修改历史](#84-交互式变基修改历史)
- [第九章 常用技巧与配置](#第九章-常用技巧与配置)
  - [9.1 常用别名设置](#91-常用别名设置)
  - [9.2 其他实用配置](#92-其他实用配置)
  - [9.3 常见问题排查](#93-常见问题排查)
- [第十章 版本发布与自动化](#第十章-版本发布与自动化github-actions--release)
  - [10.1 版本发布全流程概览](#101-版本发布全流程概览)
  - [10.2 更新包内容与版本号](#102-更新包内容与版本号编辑操作)
  - [10.3 提交改动并打标签](#103-提交改动并打标签)
  - [10.4 编写 GitHub Actions Workflow](#104-编写-github-actions-workflow)
  - [10.5 创建与更新 Release](#105-创建与更新-release)
  - [10.6 常见问题排查](#106-常见问题排查)
- [第十一章 常用命令速查表](#第十一章-常用命令速查表)
- [附录：GitHub 学习资源](#附录github-学习资源)

---

## 第一章 Git 简介

### 1.1 什么是 Git

**Git** 是一个开源的**分布式版本控制系统**，由 Linux 之父 Linus Torvalds 于 2005 年开发，用于高效地管理项目代码的版本变更。

通俗理解：Git 像一个"后悔药 + 时光机"——

- 每次修改代码都能保存一个**快照**（版本）；
- 随时可以**回退**到任意历史版本；
- 多个人可以**并行开发**同一个项目而互不干扰；
- 所有历史记录都存在**本地**，不依赖网络。

### 1.2 为什么要用 Git

| 场景 | 没有 Git | 有了 Git |
|------|---------|---------|
| 代码改坏了 | 无法恢复，只能重写 | `git checkout` 一键还原 |
| 记录修改历史 | 手动备份 `xxx_final_v2` | 每次提交自动留痕 |
| 多人协作 | 复制来复制去，冲突不断 | 分支隔离，合并可控 |
| 上线回滚 | 重新部署旧包 | `git revert` 秒级回退 |

### 1.3 Git 与 GitHub 的区别

这是新人最容易混淆的概念：

- **Git**：本地的版本控制**工具**（软件），装在你电脑上，不联网也能用；
- **GitHub**：基于 Git 的**远程代码托管平台**（网站），用来存放、分享、协作代码。

> 类比：Git 是"本地档案管理软件"，GitHub 是"云端档案库"。你可以在本地用 Git 管理，也可以把代码推到 GitHub 上和全世界协作。

常见的同类平台还有：GitLab、Gitee（码云）等。本笔记以 GitHub 为例。

### 1.4 Git 三大区域与工作流程

Git 本地有三个关键区域，理解它们是掌握 Git 的核心：

```
┌─────────────┐   git add   ┌─────────────┐   git commit   ┌─────────────┐
│  工作区      │ ──────────▶ │  暂存区      │ ─────────────▶ │  版本库      │
│  Working     │             │  Index/Stage │                │  Repository  │
│  Directory   │             │              │                │  (HEAD)      │
└─────────────┘             └─────────────┘                └─────────────┘
      ▲                            │                               │
      └────────────────────────────┴───────────────────────────────┘
```

| 区域 | 说明 | 常用命令 |
|------|------|---------|
| 工作区（Working Directory） | 你正在编辑的文件夹 | `git status` 查看状态 |
| 暂存区（Staging Area） | 准备提交的"候车区" | `git add` 放入暂存区 |
| 版本库（Repository） | 已提交的历史版本仓库 | `git commit` 提交 |

**标准提交流程（必须记住）：**

```bash
git add .          # 1. 把改动加入暂存区
git commit -m "说明"  # 2. 提交到版本库
```

---

## 第二章 安装与配置

### 2.1 Windows 安装

1. 打开官网下载页：<https://git-scm.com/download/win>
2. 下载对应版本（64 位选 `64-bit Git for Windows Setup`）；
3. 双击安装包，一路 `Next`，注意以下关键选项：
   - **Select Components**：勾选 `Git Bash Here` 和 `Git GUI Here`（方便右键打开）；
   - **Default editor**：选择你熟悉的编辑器（如 VSCode、Vim、Notepad++）；
   - **Adjusting your PATH**：选择 `Git from the command line and also from 3rd-party software`（推荐）；
   - 其余保持默认即可。
4. 安装完成后，在桌面或任意文件夹右键，看到 `Git Bash Here` 即安装成功。

> 提示：Windows 下推荐使用 **Git Bash** 终端（模拟 Linux 环境），本书所有命令在 Git Bash 中均可直接运行。

### 2.2 macOS 安装

**方式一：命令行工具（最简单）**

```bash
# 首次运行 git 会提示安装 Command Line Tools
git --version

# 或者手动安装
xcode-select --install
```

**方式二：Homebrew 安装（推荐，版本较新）**

```bash
brew install git
```

**方式三：官方安装包**

到 <https://git-scm.com/download/mac> 下载 `.dmg` 安装包安装。

### 2.3 Linux 安装

```bash
# Debian / Ubuntu
sudo apt update
sudo apt install git

# CentOS / RHEL / Fedora
sudo yum install git
# 或
sudo dnf install git

# Arch Linux
sudo pacman -S git
```

### 2.4 验证安装

```bash
git --version
# 输出示例：git version 2.43.0
```

### 2.5 首次配置（用户名与邮箱）

Git 提交记录会记录作者信息，首次使用必须配置：

```bash
# 配置全局用户名和邮箱（一次配置，全局生效）
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"

# 查看配置
git config --global --list
git config user.name   # 单独查看某项
```

> **注意**：GitHub 注册时使用的邮箱建议与这里保持一致，这样你的提交会关联到 GitHub 账号头像。也可以使用 GitHub 的隐私邮箱 `你的用户名@users.noreply.github.com`。

**配置作用域说明：**

| 作用域 | 命令 | 生效范围 |
|--------|------|---------|
| `--system` | `git config --system ...` | 整台机器所有用户 |
| `--global` | `git config --global ...` | 当前用户所有仓库（**最常用**） |
| `--local` | `git config --local ...` | 仅当前仓库 |

### 2.6 配置 SSH 密钥连接 GitHub

SSH 方式推送代码无需每次输入密码，**推荐配置**。

**Step 1：生成 SSH 密钥**

```bash
ssh-keygen -t ed25519 -C "你的邮箱@example.com"
# 或传统 RSA 方式：
# ssh-keygen -t rsa -b 4096 -C "你的邮箱@example.com"
```

一路回车（可设置密码口令），默认生成在 `~/.ssh/` 下：

- 私钥：`~/.ssh/id_ed25519`（**切勿泄露**）
- 公钥：`~/.ssh/id_ed25519.pub`（需要添加到 GitHub）

**Step 2：复制公钥**

```bash
cat ~/.ssh/id_ed25519.pub
```

全选复制输出的内容。

**Step 3：添加到 GitHub**

1. 登录 GitHub → 右上角头像 → `Settings`；
2. 左侧菜单 → `SSH and GPG keys`；
3. 点击 `New SSH key`；
4. `Title` 随便填（如 "My MacBook"），`Key` 粘贴公钥内容；
5. 点击 `Add SSH key`。

**Step 4：验证连接**

```bash
ssh -T git@github.com
# 输出：Hi <用户名>! You've successfully authenticated, but GitHub does not provide shell access.
```

出现以上提示即配置成功。

---

## 第三章 本地仓库基础操作

### 3.1 初始化仓库 git init

在一个文件夹中开启 Git 管理：

```bash
cd 你的项目目录
git init
# 输出：Initialized empty Git repository in ...
```

执行后该目录下会生成隐藏文件夹 `.git`（存放所有版本数据，**不要删除**）。

> 也可以直接克隆已有仓库，见 3.2。

### 3.2 克隆远程仓库 git clone

把 GitHub 上的项目复制到本地：

```bash
# 方式一：SSH（推荐，配置过 SSH 后免密）
git clone git@github.com:用户名/仓库名.git

# 方式二：HTTPS（需要输入账号密码 / token）
git clone https://github.com/用户名/仓库名.git

# 克隆到指定目录
git clone git@github.com:用户名/仓库名.git 我的目录

# 只克隆某个分支
git clone -b 分支名 git@github.com:用户名/仓库名.git
```

### 3.3 查看状态 git status

**最常用的命令**，随时查看仓库当前状态：

```bash
git status
# 简洁模式
git status -s   # 或 --short
```

输出的几种状态标记：

| 标记 | 含义 |
|------|------|
| `??` | 未跟踪的新文件（Untracked） |
| `M` | 已修改（Modified） |
| `A` | 已添加到暂存区（Added） |
| `D` | 已删除（Deleted） |
| `R` | 已重命名（Renamed） |

### 3.4 添加文件到暂存区 git add

```bash
git add 文件名.txt      # 添加指定文件
git add src/            # 添加整个目录
git add .               # 添加当前目录所有改动（常用）
git add *.js            # 添加所有 js 文件
git add -A              # 添加所有改动（含删除）
git add -u              # 只添加已跟踪文件的修改/删除
```

### 3.5 提交更改 git commit

```bash
# 基本提交
git commit -m "提交说明"

# 提交并跳过暂存区（已跟踪文件的修改可直接提交）
git commit -am "提交说明"

# 多行提交说明
git commit -m "标题" -m "详细描述"

# 使用编辑器编写提交说明
git commit
```

**提交信息规范（Conventional Commits，推荐）：**

```
<type>(<scope>): <subject>

示例：
feat: 新增用户登录功能
fix: 修复登录页崩溃问题
docs: 更新 README 文档
refactor: 重构订单模块代码
test: 补充单元测试
chore: 更新依赖版本
```

### 3.6 查看提交历史 git log

```bash
git log                    # 完整历史
git log --oneline          # 简洁一行式（最常用）
git log --oneline -10      # 最近 10 条
git log --graph            # 图形化查看分支结构
git log --graph --oneline --all   # 查看全部分支历史
git log --author="张三"     # 按作者过滤
git log --since="2024-01-01"      # 按时间过滤
git log --stat             # 显示文件变更统计
git log -p                 # 显示详细差异
```

### 3.7 查看文件差异 git diff

```bash
git diff                    # 工作区 vs 暂存区（未 add 的改动）
git diff --staged           # 暂存区 vs 版本库（已 add 未 commit）
git diff HEAD               # 工作区 vs 版本库
git diff 分支A 分支B         # 两个分支之间的差异
git diff 提交ID1 提交ID2     # 两个提交之间的差异
```

### 3.8 忽略文件 .gitignore

创建 `.gitignore` 文件，让 Git 忽略指定文件/目录（如编译产物、密钥、依赖包）：

```gitignore
# 忽略依赖目录
node_modules/
dist/
build/

# 忽略环境配置文件
.env
*.local

# 忽略编译产物
*.class
*.pyc
__pycache__/

# 忽略系统文件
.DS_Store
Thumbs.db

# 忽略日志
*.log

# 忽略但保留目录结构（不忽略其内部 .gitkeep）
!logs/.gitkeep
```

> - GitHub 官方提供各语言的 `.gitignore` 模板：<https://github.com/github/gitignore>
> - 若文件已被跟踪，需先移除：`git rm --cached 文件名` 再提交。

---

## 第四章 分支管理

### 4.1 分支的概念

分支是 Git 最强大的特性：每个分支是独立的工作线，互不影响，开发完再合并。

```
        main ──────────────────────▶
                    \            /
feature/login ───────\──────────/────▶ 合并回 main
```

- `main`（或 `master`）：默认主分支，放稳定可发布的代码；
- 开发新功能时从 `main` 拉一个分支，在分支上开发，完成后合并回 `main`。

### 4.2 创建与切换分支

```bash
# 查看所有分支（* 表示当前所在分支）
git branch

# 查看所有分支（含远程）
git branch -a

# 创建分支
git branch 分支名

# 切换分支
git checkout 分支名

# 创建并切换（最常用，一步到位）
git checkout -b 分支名
# 等价于：git switch -c 分支名

# 从指定提交/分支创建新分支
git branch 新分支名 目标提交ID

# 重命名分支
git branch -m 旧名 新名
```

> 新版本 Git 推荐使用 `git switch` / `git switch -c` 替代 `checkout` 切换分支，语义更清晰。

### 4.3 合并分支 git merge

```bash
# 先切到要合并到的目标分支（如 main）
git checkout main

# 把 feature 分支合并进来
git merge feature/login

# 合并时保留分支历史（--no-ff 生成合并提交，推荐用于功能分支）
git merge --no-ff feature/login

# 快速合并（默认，若目标分支没有新提交）
git merge feature/login
```

**Fast-forward 与 3-way merge：**

- **Fast-forward（快进）**：目标分支没有新提交，直接指针前移，历史是直线；
- **3-way merge（三方合并）**：两边都有新提交，生成一个合并提交节点。

### 4.4 解决合并冲突

当两个分支修改了**同一个文件的同一处**时，合并会产生冲突（Conflict）。

```bash
git merge feature/login
# CONFLICT (content): Merge conflict in index.html
```

**Step 1：查看冲突文件**

```bash
git status
# both modified: index.html
```

**Step 2：打开冲突文件，手动解决**

```
<<<<<<< HEAD
这里是 main 分支的内容
=======
这里是 feature/login 分支的内容
>>>>>>> feature/login
```

保留你想要的内容，删除 `<<<<<<<`、`=======`、`>>>>>>>` 标记行。

**Step 3：标记解决并提交**

```bash
git add index.html
git commit -m "merge: 解决 index.html 冲突"
```

### 4.5 删除分支

```bash
# 删除本地分支（需先切到其他分支）
git branch -d 分支名

# 强制删除未合并的分支
git branch -D 分支名

# 删除远程分支
git push origin --delete 分支名
```

### 4.6 分支命名规范

推荐语义化命名：

| 类型 | 格式 | 示例 |
|------|------|------|
| 功能 | `feat/xxx` | `feat/login` |
| 修复 | `fix/xxx` | `fix/pay-bug` |
| 文档 | `docs/xxx` | `docs/api-guide` |
| 重构 | `refactor/xxx` | `refactor/user-service` |
| 发布 | `release/xxx` | `release/v1.2.0` |

---

## 第五章 远程仓库与 GitHub 协作

### 5.1 关联远程仓库

```bash
# 查看远程仓库
git remote -v

# 添加远程仓库（origin 是远程仓库的默认别名）
git remote add origin git@github.com:用户名/仓库名.git

# 修改远程仓库地址
git remote set-url origin git@github.com:用户名/仓库名.git

# 删除远程仓库关联
git remote remove origin
```

**在 GitHub 上创建仓库后，本地已有项目如何关联：**

```bash
git init
git add .
git commit -m "first commit"
git branch -M main              # 主分支重命名为 main
git remote add origin git@github.com:用户名/仓库名.git
git push -u origin main         # 首次推送并建立关联
```

### 5.2 推送代码 git push

```bash
# 推送当前分支到远程
git push

# 首次推送并建立上游关联（-u 只需第一次）
git push -u origin 分支名

# 推送所有分支
git push --all

# 强制推送（覆盖远程，危险！谨慎使用）
git push --force
git push --force-with-lease   # 更安全的强制推送（推荐）
```

> **警告**：`--force` 会覆盖远程历史，可能摧毁他人提交。多人协作时优先用 `--force-with-lease`。

### 5.3 拉取代码 git pull 与 git fetch

```bash
# fetch：只下载远程更新，不自动合并（安全，先看再合）
git fetch origin
git fetch origin main

# pull：下载并合并（相当于 fetch + merge）
git pull
git pull origin main

# pull 时用变基代替合并（保持历史干净，推荐配合个人分支）
git pull --rebase
```

**fetch vs pull 对比：**

| 命令 | 下载 | 合并 | 适用场景 |
|------|------|------|---------|
| `git fetch` | ✅ | ❌ | 先查看远程有哪些新内容 |
| `git pull` | ✅ | ✅ | 直接同步并合并 |

### 5.4 GitHub 工作流程（Fork + Pull Request）

这是 GitHub 上**最标准的开源协作流程**：

```
Fork（复制别人的仓库到自己账号）
   │
   ▼
Clone（克隆到自己电脑）
   │
   ▼
创建分支开发（git checkout -b feature/xxx）
   │
   ▼
提交并推送（git add / commit / push）
   │
   ▼
Pull Request（在 GitHub 上发起合并请求）
   │
   ▼
项目维护者 review 后 Merge（合并）
```

**Pull Request（PR）操作步骤：**

1. 在 GitHub 打开目标项目 → 点右上角 **Fork**（把仓库复制到自己账号下）；
2. `git clone` 自己的 fork 到本地；
3. 创建功能分支并开发：
   ```bash
   git checkout -b feature/我的功能
   # ...开发代码...
   git add . && git commit -m "feat: xxx"
   git push -u origin feature/我的功能
   ```
4. 回到 GitHub 自己 fork 的仓库，点 **Compare & pull request**；
5. 填写 PR 标题和描述（说明改了什么、为什么改、如何测试）；
6. 点击 **Create pull request** 提交；
7. 等待维护者 review，根据反馈修改后再次 push（PR 会自动更新）。

**保持 fork 与上游同步（重要）：**

```bash
# 添加上游仓库
git remote add upstream git@github.com:原项目作者/仓库名.git

# 拉取上游最新代码
git fetch upstream

# 切回自己的 main 并合并
git checkout main
git merge upstream/main

# 推送到自己的 fork
git push
```

### 5.5 GitHub 常用页面与操作

| 页面/功能 | 说明 |
|-----------|------|
| **Code** | 代码浏览，可下载 ZIP、复制克隆地址 |
| **Issues** | 问题/需求跟踪（相当于工单系统） |
| **Pull Requests** | 合并请求管理 |
| **Actions** | CI/CD 持续集成（自动化测试、构建、部署） |
| **Releases** | 发布版本（配合 Tag 使用） |
| **Star / Fork / Watch** | 收藏 / 复制 / 关注动态 |
| **README.md** | 项目说明文档（展示在仓库首页） |
| **LICENSE** | 开源许可证 |

---

## 第六章 撤销与回退

撤销是新人最容易慌的场景，一张表理清楚：

| 场景 | 命令 | 说明 |
|------|------|------|
| 工作区改乱了，还没 add | `git checkout -- 文件` | 丢弃工作区修改 |
| add 到暂存区了，想撤出 | `git reset HEAD 文件` | 取消暂存 |
| commit 提交了，想撤销提交但保留代码 | `git reset --soft HEAD~1` | 回退到提交前 |
| commit 提交了，想撤销提交和暂存 | `git reset --mixed HEAD~1` | 回退到工作区 |
| commit 提交了，想连代码一起回退 | `git reset --hard HEAD~1` | ⚠️ 危险，代码丢失 |
| 已经 push 到远程，想回退 | `git revert 提交ID` | 生成反向提交（推荐） |
| 想临时保存当前改动 | `git stash` | 暂存工作区 |

### 6.1 撤销工作区修改

```bash
# 丢弃单个文件的修改（恢复到暂存区/版本库状态）
git checkout -- 文件名
git restore 文件名        # 新语法（推荐）

# 丢弃所有未暂存的修改
git restore .
git checkout -- .
```

### 6.2 撤销暂存区操作

```bash
# 把文件从暂存区移出（不改变文件内容）
git reset HEAD 文件名
git restore --staged 文件名   # 新语法（推荐）

# 全部移出
git reset HEAD
git restore --staged .
```

### 6.3 撤销提交 git reset 与 git revert

**`git reset`（回退历史指针，适合本地未推送的提交）**

```bash
# 回退最近一次提交，保留改动在工作区（--soft 保留在暂存区）
git reset --soft HEAD~1
git reset --soft 提交ID

# 回退到某个提交，保留改动在工作区（--mixed，默认）
git reset 提交ID

# 彻底回退，丢弃改动（⚠️ 不可恢复）
git reset --hard 提交ID
```

**`git revert`（生成反向提交，适合已推送到远程的提交）**

```bash
# 撤销指定提交，生成一个新的"反向"提交
git revert 提交ID

# 多人协作场景推荐：不改变历史，其他人都能正常 pull
git revert HEAD
```

> **何时用 reset 何时用 revert？**
> - 提交**还没推送**到远程 → 用 `reset`，历史干净；
> - 提交**已经推送**、其他人可能已拉取 → 用 `revert`，避免历史混乱。

### 6.4 临时保存 git stash

开发到一半需要切换分支，又不想提交半成品代码：

```bash
git stash                  # 保存当前工作区改动
git stash list             # 查看暂存的列表
git stash pop              # 恢复最近一次暂存并删除记录
git stash apply            # 恢复但不删除记录
git stash drop             # 丢弃某条暂存
git stash clear            # 清空所有暂存
git stash save "说明"       # 带说明保存
```

### 6.5 找回丢失的提交 git reflog

Git 会记录**所有**指针移动的历史，包括被 reset 掉的提交：

```bash
git reflog
# 输出示例：
# abc1234 (HEAD -> main) HEAD@{0}: reset: moving to abc1234
# def5678 HEAD@{1}: commit: 被误删的提交

# 找回被 reset --hard 误删的提交
git reset --hard def5678
```

> reflog 是"后悔药中的后悔药"，`reset --hard` 丢的提交一般都能用 reflog 找回。

---

## 第七章 标签 Tag

标签用于给关键节点打标记（如版本发布 v1.0.0）。

### 7.1 创建标签

```bash
# 给当前提交打轻量标签
git tag v1.0.0

# 给指定提交打标签
git tag v1.0.0 提交ID

# 创建带注释的标签（推荐，含标签作者、日期、说明）
git tag -a v1.0.0 -m "发布 1.0.0 版本"

# 查看所有标签
git tag
git tag -l "v1.*"

# 查看标签详情
git show v1.0.0
```

### 7.2 推送与删除标签

```bash
# 推送单个标签
git push origin v1.0.0

# 推送所有标签
git push --tags

# 删除本地标签
git tag -d v1.0.0

# 删除远程标签
git push origin --delete v1.0.0
# 或
git push origin :refs/tags/v1.0.0
```

> GitHub 上配合 **Releases** 页面使用：点 `Create a new release` 选择标签即可发布版本，支持附带安装包和更新日志。

---

## 第八章 高级操作

### 8.1 变基 git rebase

`rebase` 可以把分支的提交"移植"到另一个分支顶端，让历史呈线性，更清晰。

```bash
# 把当前分支的提交，变基到 main 的顶端
git checkout feature/login
git rebase main

# 拉取时用变基代替合并
git pull --rebase
```

**merge vs rebase 对比：**

| 方式 | 历史形态 | 优点 | 缺点 |
|------|---------|------|------|
| `merge` | 有合并节点，非直线 | 保留真实历史，安全 | 历史较杂乱 |
| `rebase` | 线性直线 | 历史干净整洁 | 改写历史，需小心 |

> **铁律**：**永远不要对已推送到远程、且多人共用的分支执行 rebase**。只对本地未推送的个人分支使用。

### 8.2 挑选提交 git cherry-pick

把其他分支的**某个提交**复制到当前分支：

```bash
# 把 commitA 应用到当前分支
git cherry-pick commitA

# 连续挑选多个
git cherry-pick commitA commitB

# 挑选并修改提交信息
git cherry-pick commitA -x   # 添加来源信息
```

适用场景：修复分支的 bug 提交，想同步到发布分支。

### 8.3 修改最近一次提交 git commit --amend

```bash
# 修改最近一次提交的信息
git commit --amend -m "新的提交说明"

# 往最近一次提交里补充文件（忘记 add 的文件）
git add 遗漏的文件
git commit --amend --no-edit   # --no-edit 表示保留原提交说明
```

> 注意：`amend` 会改写提交 ID，只适合**未推送**的提交。

### 8.4 交互式变基修改历史

对最近 N 个提交进行整理（重排、合并、改说明）：

```bash
git rebase -i HEAD~3
```

会打开编辑器，每行一个提交，可用的操作：

| 命令 | 简写 | 含义 |
|------|------|------|
| `pick` | `p` | 保留该提交 |
| `reword` | `r` | 修改提交说明 |
| `edit` | `e` | 停止并修改该提交 |
| `squash` | `s` | 合并到上一个提交 |
| `fixup` | `f` | 合并到上一个提交（丢弃说明） |
| `drop` | `d` | 删除该提交 |

示例：把最近 3 个提交合并成 1 个

```
pick abc111 功能开发第一步
squash def222 功能开发第二步
squash ghi333 功能开发第三步
```

保存退出后，Git 会提示输入合并后的提交说明。

---

## 第九章 常用技巧与配置

### 9.1 常用别名设置

用别名缩短高频命令：

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.lg "log --oneline --graph --all"
git config --global alias.unstage "reset HEAD --"
git config --global alias.last "log -1 HEAD"

# 配置后即可使用
git st
git co -b feature/xxx
git lg
```

### 9.2 其他实用配置

```bash
# 中文乱码修复
git config --global core.quotepath false

# 提交时自动转换换行符
# macOS/Linux：
git config --global core.autocrlf input
# Windows：
git config --global core.autocrlf true

# 缓存账号密码（HTTPS 方式，15 分钟）
git config --global credential.helper cache

# 默认编辑器
git config --global core.editor "code --wait"   # VSCode

# 设置默认推送分支策略
git config --global push.default simple

# 忽略文件权限变化（Windows 与 Linux 同步场景有用）
git config core.fileMode false
```

### 9.3 常见问题排查

**Q1：提交时提示 `Please tell me who you are`**
```bash
git config --global user.name "名字"
git config --global user.email "邮箱"
```

**Q2：推送被拒绝 `non-fast-forward`（远程有新提交）**
```bash
# 先拉取合并，再推送
git pull --rebase
git push
```

**Q3：提交到了错误的分支**
```bash
git reset --soft HEAD~1     # 撤销提交，保留改动
git stash                    # 暂存改动
git checkout 正确分支
git stash pop                # 恢复改动
git add . && git commit -m "提交说明"
```

**Q4：误删了文件还没提交**
```bash
git checkout -- 文件名   # 或 git restore 文件名
```

**Q5：`git pull` 出现冲突**
```bash
# 中止拉取
git merge --abort
# 或处理冲突后提交
git add 冲突文件
git commit
```

**Q6：忘记 .gitignore 导致把密钥提交了**
```bash
# 从 Git 中移除跟踪（不删本地文件）
git rm --cached .env
git add .env 到 .gitignore
git commit -m "chore: 移除敏感文件"
# 注意：历史提交中仍有该文件，需用 git filter-repo / BFG 彻底清除
```

**Q7：查看某行代码是谁改的**
```bash
git blame 文件名
```

---

## 第十章 版本发布与自动化（GitHub Actions + Release）

发布一个新版本，本质是：**改好代码 → 打 tag → 推送触发自动化构建 → 产出各平台安装包 → 挂到 Release 上**。本章把这条链路串起来，重点讲清三件事——更新包的编辑操作、调用 workflow 流程、用 git 更新 Release 与 tag。

### 10.1 版本发布全流程概览

完整发布链路：

```
① 修改代码 / 更新版本号 / 更新变更日志（编辑操作）
        │
        ▼
② git add && git commit（提交改动）
        │
        ▼
③ git tag -a v1.1.0（打版本标签）
        │
        ▼
④ git push --follow-tags（推送代码与标签）
        │
        ▼
⑤ 触发 GitHub Actions Workflow（自动构建各平台 pkg 包）
        │
        ▼
⑥ 创建 / 更新 Release（自动挂载构建产物）
```

> 核心理解：**tag 是整条链路的"扳机"**。推送 tag 会自动触发 workflow，workflow 构建出各平台的包，再自动发布到 Release。一次 push，全流程自动化。

### 10.2 更新包内容与版本号（编辑操作）

发布前先完成代码层面的"编辑操作"，共三步：

**Step 1：修改功能代码或修复 Bug**

直接编辑源码，随后正常提交。

**Step 2：更新版本号**

不同语言/工具的版本号位置不同：

| 语言/工具 | 版本号位置 | 示例 |
|-----------|-----------|------|
| Python (pyproject.toml) | `[project] version = "..."` | `version = "0.1.1"` |
| Python (setup.py) | `version="..."` | `version="0.1.1"` |
| Node.js (package.json) | `"version": "..."` | `"version": "0.1.1"` |
| Rust (Cargo.toml) | `[package] version = "..."` | `version = "0.1.1"` |
| Go | 无固定字段，构建时注入 | `-X main.version=0.1.1` |

**Step 3：更新变更日志**

在 `CHANGELOG.md` 或 Release Notes 中记录本次改动。

**版本号规范（语义化版本 SemVer）：`主版本.次版本.修订号`**

| 变更类型 | 升级位置 | 示例 |
|---------|---------|------|
| 不兼容的大改动 | 主版本 MAJOR | `0.1.0` → `1.0.0` |
| 新增功能（向后兼容） | 次版本 MINOR | `1.0.0` → `1.1.0` |
| Bug 修复 | 修订号 PATCH | `1.1.0` → `1.1.1` |

### 10.3 提交改动并打标签

```bash
# 1. 提交所有改动
git add .
git commit -m "chore: 发布 v1.1.0，新增 xxx 功能"

# 2. 打带注释的标签（推荐，含作者/日期/说明）
git tag -a v1.1.0 -m "Release v1.1.0"

# 3. 推送代码与标签
git push origin main           # 推送代码
git push origin v1.1.0         # 推送单个标签

# 或一步到位：推送代码，并附带所有可达的带注释标签
git push --follow-tags
```

> `--follow-tags` 只会推送"能被本次推送到达"的带注释标签，避免误推无关标签，安全高效。

### 10.4 编写 GitHub Actions Workflow

Workflow 是 GitHub 的自动化流水线，定义在仓库的 `.github/workflows/*.yml` 文件中。以下是一个以 Python（uv）项目为例、支持多平台矩阵构建、并在打 tag 时自动发布 Release 的完整示例：

```yaml
# .github/workflows/release.yml
name: Build and Release

on:
  push:
    tags:
      - 'v*'                    # 推送 v 开头的标签时触发

jobs:
  build:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]   # 各平台并行构建
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install uv
        uses: astral-sh/setup-uv@v3

      - name: Build package
        run: uv build             # 在 dist/ 生成 sdist + wheel

      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: dist-${{ matrix.os }}
          path: dist/

  release:
    needs: build
    runs-on: ubuntu-latest
    permissions:
      contents: write             # 必须授予写权限才能创建 Release
    steps:
      - uses: actions/checkout@v4

      - name: Download all artifacts
        uses: actions/download-artifact@v4
        with:
          path: dist
          merge-multiple: true     # 合并各平台产物

      - name: Create Release
        uses: softprops/action-gh-release@v2
        with:
          files: dist/**           # 上传产物到 Release
          generate_release_notes: true   # 自动生成发布说明
```

关键配置说明：

| 配置 | 作用 |
|------|------|
| `on.push.tags: ['v*']` | 只有推送 `v` 开头标签才触发，避免每次 push 都构建 |
| `strategy.matrix` | 多平台并行构建，产出各平台 pkg 包 |
| `permissions.contents: write` | 授予创建 Release 的权限（默认只读，缺失会导致失败） |
| `softprops/action-gh-release` | 自动创建 Release 并上传 `files` 指定的产物 |

> 若需要各平台的**独立可执行文件**（如 PyInstaller 打包出的 exe / macOS 可执行程序），在 `uv build` 之外补充打包步骤，按 `${{ matrix.os }}` 区分产物即可。Go 项目则常用 `goreleaser`，Node 项目常用 `npm pack` 或 `pkg`，思路一致。

### 10.5 创建与更新 Release

**方式一：Workflow 自动创建（推荐）**

按 10.4 配置后，`git push --follow-tags` 即可全自动完成"构建 → 上传产物 → 创建 Release"，无需手动操作。

**方式二：命令行手动创建（gh CLI）**

```bash
# 安装并登录 GitHub CLI
brew install gh
gh auth login

# 基于已有 tag 创建 Release，自动生成发布说明
gh release create v1.1.0 --generate-notes

# 附带构建产物
gh release create v1.1.0 dist/*.whl dist/*.tar.gz --generate-notes

# 查看 Release 列表
gh release list

# 往已有 Release 追加产物
gh release upload v1.1.0 dist/*.whl

# 删除某个 Release（连同对应产物）
gh release delete v1.0.0
```

**方式三：网页手动创建**

GitHub 仓库 → `Releases` → `Draft a new release` → 选择 tag → 填写说明 → 上传产物 → `Publish release`。

**Release 与 tag 的关系：**

| 概念 | 说明 |
|------|------|
| tag | 指向某个提交的"不可变标记"，属于 Git 本身 |
| Release | GitHub 平台概念，挂在 tag 之上，可附带说明、安装包、源码 |

一个 tag 最多对应一个 Release；删除 tag 前需先删除对应的 Release。

### 10.6 常见问题排查

**Q1：推送 tag 后 workflow 没有触发**

```yaml
# 确认触发规则匹配正确
on:
  push:
    tags:
      - 'v*'
```

同时确认 workflow 文件位于默认分支（main/master）上，且文件名以 `.yml` 或 `.yaml` 结尾。

**Q2：Release 创建失败，提示权限不足**

```yaml
# 在 release job 中显式声明写权限
permissions:
  contents: write
```

**Q3：tag 已存在，重新打标签报错**

```bash
git tag -d v1.1.0                          # 删除本地 tag
git tag -a v1.1.0 -m "说明" 提交ID          # 重新指向正确提交
git push origin :refs/tags/v1.1.0          # 删除远程旧 tag
git push origin v1.1.0                     # 推送新 tag
```

**Q4：版本号写错了，想换个版本重新发布**

```bash
# 撤销刚才的提交（保留代码改动）
git reset --soft HEAD~1
# 修改版本号后重新提交、打新 tag、推送
```

---

## 第十一章 常用命令速查表

### 仓库操作

| 命令 | 作用 |
|------|------|
| `git init` | 初始化仓库 |
| `git clone <url>` | 克隆远程仓库 |
| `git remote add origin <url>` | 关联远程仓库 |
| `git remote -v` | 查看远程仓库 |

### 日常提交

| 命令 | 作用 |
|------|------|
| `git status` | 查看状态 |
| `git add <file>` / `git add .` | 添加到暂存区 |
| `git commit -m "说明"` | 提交 |
| `git commit -am "说明"` | 提交已跟踪文件 |
| `git log --oneline` | 查看提交历史 |
| `git diff` | 查看差异 |
| `git show <commit>` | 查看某次提交详情 |

### 分支操作

| 命令 | 作用 |
|------|------|
| `git branch` | 查看分支 |
| `git branch <name>` | 创建分支 |
| `git checkout -b <name>` / `git switch -c <name>` | 创建并切换 |
| `git checkout <name>` / `git switch <name>` | 切换分支 |
| `git merge <name>` | 合并分支 |
| `git branch -d <name>` | 删除分支 |

### 远程同步

| 命令 | 作用 |
|------|------|
| `git push` | 推送代码 |
| `git push -u origin <branch>` | 首次推送并建立关联 |
| `git pull` | 拉取并合并 |
| `git fetch` | 拉取不合并 |
| `git push origin --delete <branch>` | 删除远程分支 |

### 撤销与回退

| 命令 | 作用 |
|------|------|
| `git restore <file>` | 丢弃工作区修改 |
| `git restore --staged <file>` | 取消暂存 |
| `git reset --soft HEAD~1` | 撤销提交保留改动 |
| `git reset --hard <commit>` | ⚠️ 彻底回退 |
| `git revert <commit>` | 反向提交（远程安全） |
| `git stash` / `git stash pop` | 暂存 / 恢复改动 |
| `git reflog` | 查看指针历史 |

### 其他

| 命令 | 作用 |
|------|------|
| `git tag -a v1.0 -m "说明"` | 打标签 |
| `git push --follow-tags` | 推送代码并附带标签 |
| `gh release create <tag>` | 创建 Release |
| `git cherry-pick <commit>` | 挑选提交 |
| `git rebase <branch>` | 变基 |
| `git blame <file>` | 查看逐行作者 |
| `git config --global --list` | 查看全局配置 |

---

## 附录：GitHub 学习资源

| 资源 | 地址 | 说明 |
|------|------|------|
| Git 官方文档 | <https://git-scm.com/doc> | 最权威的官方手册 |
| GitHub Docs | <https://docs.github.com/zh> | GitHub 官方中文文档 |
| GitHub 技能课程 | <https://skills.github.com> | 官方互动式实战课程（强烈推荐） |
| Git 官方电子书（Pro Git） | <https://git-scm.com/book/zh/v2> | 免费中文书，进阶必读 |
| GitHub 开源社区 | <https://github.com/explore> | 看别人代码，学习最佳实践 |
| gitignore 模板 | <https://github.com/github/gitignore> | 各语言忽略文件模板 |

**新人的第一条建议路径：**

1. 按第二章完成安装与 SSH 配置；
2. 在 GitHub 上创建一个仓库，练习第三章的基础操作；
3. 用 `git checkout -b` 开分支改代码，体验第四章的分支与合并；
4. 找一个小型开源项目，体验第五章的 Fork + PR 全流程；
5. 遇到误操作，翻第六章的撤销指南，配合 `git reflog` 大胆练习。

> 学习 Git 最好的方式就是"大胆乱来，随手 reflog"。所有操作在本地仓库都能练，Git 的容错能力远比你想的强。

---

*本文档结束，祝皇上学习顺利。*
