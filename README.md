# Python 与 PyTorch 学习笔记

我从 Python 数据处理和面向对象编程学起，逐步练习数组运算、神经网络与模型训练，为算法和模型训练相关实习做准备。这里保留我的学习过程，也按知识顺序整理成可以逐节运行的笔记。

**从这里开始** · [Python](01-Python/README.md) → [NumPy](02-NumPy/README.md) → [PyTorch](03-PyTorch/README.md)

## 用 Colab 运行笔记

1. 在目录点击 **Colab**，或打开一讲，点击顶部的 **Open in Colab**。按提示登录 Google 账号。
2. 从上往下点击代码左侧的 ▶，或按 **Shift + Enter** 运行当前单元并跳到下一个。首次运行时等待连接完成。
3. 想保留练习结果，先选「文件 → 在云端硬盘中保存副本」，再在副本里修改和运行。

[如何把修改保存到 GitHub](docs/02-Colab使用指南.md)

## 01 · Python

[廖雪峰《Python 教程》](https://liaoxuefeng.com/books/python/introduction/index.html) 与 ChatGPT 辅助讲解、练习

**[Python 完整学习目录 · 25 讲与 3 篇附录](01-Python/README.md)**

| 顺序 | 章节 | 复习重点 | 本章第一篇 |
|---|---|---|---|
| 01–03 | [环境与入门](01-Python/README.md#01-环境与入门) | 检查解释器，熟悉命令行、IDE 和输入输出 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E7%8E%AF%E5%A2%83%E4%B8%8E%E5%85%A5%E9%97%A8/01-Python%20%E6%9C%AC%E6%9C%BA%E7%8A%B6%E6%80%81.ipynb) |
| 04–09 | [数据类型与容器](01-Python/README.md#02-数据类型与容器) | 从变量和编码到字符串、切片、字典与集合 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B%E4%B8%8E%E5%AE%B9%E5%99%A8/04-%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B%EF%BC%8C%E5%8F%98%E9%87%8F.ipynb) |
| 10–16 | [流程控制与函数](01-Python/README.md#03-流程控制与函数) | 从分支、循环到函数，用变量绑定理解参数传递 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/03-%E6%B5%81%E7%A8%8B%E6%8E%A7%E5%88%B6%E4%B8%8E%E5%87%BD%E6%95%B0/10-%E6%9D%A1%E4%BB%B6%E5%88%A4%E6%96%AD.ipynb) |
| 17–21 | [数据处理与综合练习](01-Python/README.md#04-数据处理与综合练习) | 从成绩统计到模型评分、排序和分组汇总 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/04-%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86%E4%B8%8E%E7%BB%BC%E5%90%88%E7%BB%83%E4%B9%A0/17-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E6%A3%80%E9%AA%8C.ipynb) |
| 22–25 | [面向对象编程](01-Python/README.md#05-面向对象编程) | 从类与实例到继承、组合和梯度下降 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/05-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/22-%E7%B1%BB%E4%B8%8E%E5%AF%B9%E8%B1%A1.ipynb) |
| 26–28 | [附录](01-Python/README.md#06-附录) | 本地项目搭建、环境原理与运行过程 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/06-%E9%99%84%E5%BD%95/26-%E4%BB%8E%E9%9B%B6%E5%BB%BA%E7%AB%8B%E4%B8%80%E4%B8%AAPython%E9%A1%B9%E7%9B%AE.ipynb) |

## 02 · NumPy

[斯坦福大学 CS231n · Python NumPy Tutorial](https://cs231n.github.io/python-numpy-tutorial/#numpy)

| 阅读笔记 | 练习重点 | 在线运行 |
|---|---|---|
| [01 数组基础-Arrays](02-NumPy/01-数组基础-Arrays.ipynb) | 创建数组、查看 shape | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/02-NumPy/01-%E6%95%B0%E7%BB%84%E5%9F%BA%E7%A1%80-Arrays.ipynb) |
| [02 数据类型-Datatypes](02-NumPy/02-数据类型-Datatypes.ipynb) | 推断和指定 dtype | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/02-NumPy/02-%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B-Datatypes.ipynb) |
| [03 数组运算-Array-Math](02-NumPy/03-数组运算-Array-Math.ipynb) | 逐元素运算与矩阵乘法 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/02-NumPy/03-%E6%95%B0%E7%BB%84%E8%BF%90%E7%AE%97-Array-Math.ipynb) |
| [04 广播机制-Broadcasting](02-NumPy/04-广播机制-Broadcasting.ipynb) | 对比循环、复制和广播 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/02-NumPy/04-%E5%B9%BF%E6%92%AD%E6%9C%BA%E5%88%B6-Broadcasting.ipynb) |

## 03 · PyTorch

参考资料：[PyTorch 官方教程 · Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)

[我的 PyTorch 笔记](03-PyTorch/01-Learn-the-Basics/README.md)

## 学习记录与工具

[学习日志](docs/05-学习日志.md) · [GitHub 操作手册](docs/01-GitHub操作手册.md) · [模板使用指南](docs/03-Notebook学习模板使用指南.md) · [写作规范](docs/04-Notebook写作规范.md) · [笔记模板](docs/templates/Notebook学习模板.ipynb)
