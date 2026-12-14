# 用 Notebook 学习模板写第一篇笔记

[在 Colab 打开模板](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/docs/templates/Notebook%E5%AD%A6%E4%B9%A0%E6%A8%A1%E6%9D%BF.ipynb) · [预览原始模板](templates/Notebook学习模板.ipynb)

## 1. 创建自己的副本

在 Colab 选择「文件 → 在云端硬盘中保存副本」。打开副本，点击左上角文件名，改为 `01-张量-Tensors.ipynb`。如果只用 GitHub，也可以直接在当前会话编辑，完成后按第 3 步另存到新路径。

## 2. 按模板填写内容

双击文本单元编辑说明，选中代码单元后按 `Shift + Enter` 运行。下面用 PyTorch 张量举例。

- **标题与资料**　把「第 XX 讲 · 主题」改为「第 01 讲 · 张量」，填入学习日期、[官方教程链接](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html)和前置知识「NumPy 数组」。
- **学习目标**　写下一个可验证的问题，例如「如何把 6 个数排成 2 行 3 列？」
- **核心概念与我的理解**　用自己的话解释形状和元素总数的关系。
- **示例与预期输出**　先预测输出，再把下面的代码放进第一个空白代码单元。

```python
import torch

x = torch.arange(6).reshape(2, 3)
print(x.shape)  # torch.Size([2, 3])
```

在「独立练习」下的第二个代码单元里，把同一组数排成 3 行 2 列。试着解释为什么不能排成 2 行 4 列。把遇到的问题和解决过程写在最后的文本单元里，再补上本节总结与参考链接。

## 3. 保存到 GitHub

重启运行时并全部运行，确认示例和练习都能独立于之前的会话执行。选择「文件 → 在 GitHub 中保存副本」，选择仓库 `cauchy710/python-pytorch-learning` 和分支 `main`。

**把文件路径改为新章节的完整路径，避免覆盖原模板。** 本例可用以下路径，若已有同名笔记，请先确认是否要更新它。

```text
03-PyTorch/01-Learn-the-Basics/01-张量-Tensors.ipynb
```

提交后在 GitHub 打开新文件，检查代码和输出，并在[章节目录](../03-PyTorch/01-Learn-the-Basics/README.md)和[首页](../README.md)补上笔记链接。

[Colab 保存步骤](02-Colab使用指南.md) · [Notebook 写作规范](04-Notebook写作规范.md)
