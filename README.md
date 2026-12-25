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

### Python 入门

[Python 入门与环境笔记](Python学习笔记_Colab交互版/README.md) · 13 讲、本机环境笔记、3 篇附录，每篇均有 Open in Colab 按钮。

### 基础语法与数据处理

| 阅读笔记 | 练习重点 | 在线运行 |
|---|---|---|
| [01 基础语法检验](01-Python/01-基础语法与数据处理/01-基础语法检验.ipynb) | 列表、引用与可变默认参数 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E6%A3%80%E9%AA%8C.ipynb) |
| [02 高频语法基础](01-Python/01-基础语法与数据处理/02-高频语法基础.ipynb) | 解包、enumerate、zip、字典与推导式 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/02-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E5%9F%BA%E7%A1%80.ipynb) |
| [03 高频语法进阶](01-Python/01-基础语法与数据处理/03-高频语法进阶.ipynb) | lambda、排序、any 与 all | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/03-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E8%BF%9B%E9%98%B6.ipynb) |
| [04 高频语法综合练习](01-Python/01-基础语法与数据处理/04-高频语法综合练习.ipynb) | 计算模型平均分并筛选、排序 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/04-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E7%BB%BC%E5%90%88%E7%BB%83%E4%B9%A0.ipynb) |
| [05 AI数据处理综合实践](01-Python/01-基础语法与数据处理/05-AI数据处理综合实践.ipynb) | 按模型分组并汇总评分 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/05-AI%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86%E7%BB%BC%E5%90%88%E5%AE%9E%E8%B7%B5.ipynb) |

### 面向对象编程

| 阅读笔记 | 练习重点 | 在线运行 |
|---|---|---|
| [01 对象与变量绑定](01-Python/02-面向对象编程/01-对象与变量绑定.ipynb) | 对象标识、可变性与重新绑定 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/01-%E5%AF%B9%E8%B1%A1%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.ipynb) |
| [02 类与对象](01-Python/02-面向对象编程/02-类与对象.ipynb) | 类、实例、属性与方法 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/02-%E7%B1%BB%E4%B8%8E%E5%AF%B9%E8%B1%A1.ipynb) |
| [03 实例化与属性](01-Python/02-面向对象编程/03-实例化与属性.ipynb) | self、__init__ 与多项式练习 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/03-%E5%AE%9E%E4%BE%8B%E5%8C%96%E4%B8%8E%E5%B1%9E%E6%80%A7.ipynb) |
| [04 继承与方法重写及super](01-Python/02-面向对象编程/04-继承与方法重写及super.ipynb) | 用学生与研究生理解继承 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/04-%E7%BB%A7%E6%89%BF%E4%B8%8E%E6%96%B9%E6%B3%95%E9%87%8D%E5%86%99%E5%8F%8Asuper.ipynb) |
| [05 多态封装与组合](01-Python/02-面向对象编程/05-多态封装与组合.ipynb) | 用线性层和梯度下降练习组合 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/05-%E5%A4%9A%E6%80%81%E5%B0%81%E8%A3%85%E4%B8%8E%E7%BB%84%E5%90%88.ipynb) |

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
