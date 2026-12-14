# 从当前笔记文件夹上传到 GitHub

> 这是首次建仓时的操作记录。已有仓库请跳过初始化。

## 第一次：连接已有仓库（当前目录已完成）

打开 PowerShell，逐行执行。你的上层目录也有 Git 仓库，所以第一行要进入放着 4 份笔记的 `pythonV2_0`。远程 `main` 已有提交，最后两行会接上它的历史，并设置以后 `git push` 的目的地。

```powershell
cd E:\code_all\python-test\gpt_python\pythonV2_0
git init
git remote add origin https://github.com/cauchy710/python-pytorch-learning.git
git fetch origin
git switch --track origin/main
```

每行成功后再继续。如果最后一步提示同名文件会被覆盖，先停下并保留本地文件。

## 第一次上传，以及以后每天更新

保存当天的笔记、脚本或其他学习文件，然后在仓库目录的 PowerShell 中执行下面三行。把引号里的说明改成当天的学习内容。

```powershell
git add -A
git commit -m "整理 Python 学习笔记"
git push
```

`git add -A` 会暂存整个仓库里的新增、修改和删除，包括子文件夹中的 `.py` 脚本、`.ipynb` 笔记和 `.md` 手册。Git 会按仓库现有的 `.gitignore` 跳过 Jupyter 自动生成的 `.ipynb_checkpoints` 目录。

`git commit` 把暂存的改动保存为本地版本，`git push` 将这个版本上传到[你的 GitHub 仓库](https://github.com/cauchy710/python-pytorch-learning)。
