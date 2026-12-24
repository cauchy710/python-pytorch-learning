# 01 · Python

[返回首页](../README.md) · [下一章 NumPy](../02-NumPy/README.md)

先用模型评分练习分组和排序，再把数据与操作封装成类。学到 PyTorch 的 `nn.Module` 时，可以回看继承、`super()` 与组合。

学习资料包括[廖雪峰《Python 教程》](https://liaoxuefeng.com/books/python/introduction/index.html) 与 ChatGPT 辅助讲解、练习。

### Python 入门

[Python 入门与环境笔记](../Python学习笔记_Colab交互版/README.md) · 13 讲、导读与环境笔记、3 篇附录，每篇均有 Open in Colab 按钮。

### 基础语法与数据处理

| 阅读笔记 | 练习重点 | 在线运行 |
|---|---|---|
| [01 基础语法检验](01-基础语法与数据处理/01-基础语法检验.ipynb) | 列表、引用与可变默认参数 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E6%A3%80%E9%AA%8C.ipynb) |
| [02 高频语法基础](01-基础语法与数据处理/02-高频语法基础.ipynb) | 解包、enumerate、zip、字典与推导式 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/02-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E5%9F%BA%E7%A1%80.ipynb) |
| [03 高频语法进阶](01-基础语法与数据处理/03-高频语法进阶.ipynb) | lambda、排序、any 与 all | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/03-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E8%BF%9B%E9%98%B6.ipynb) |
| [04 高频语法综合练习](01-基础语法与数据处理/04-高频语法综合练习.ipynb) | 计算模型平均分并筛选、排序 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/04-%E9%AB%98%E9%A2%91%E8%AF%AD%E6%B3%95%E7%BB%BC%E5%90%88%E7%BB%83%E4%B9%A0.ipynb) |
| [05 AI数据处理综合实践](01-基础语法与数据处理/05-AI数据处理综合实践.ipynb) | 按模型分组并汇总评分 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/01-%E5%9F%BA%E7%A1%80%E8%AF%AD%E6%B3%95%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86/05-AI%E6%95%B0%E6%8D%AE%E5%A4%84%E7%90%86%E7%BB%BC%E5%90%88%E5%AE%9E%E8%B7%B5.ipynb) |

### 面向对象编程

| 阅读笔记 | 练习重点 | 在线运行 |
|---|---|---|
| [01 对象与变量绑定](02-面向对象编程/01-对象与变量绑定.ipynb) | 对象标识、可变性与重新绑定 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/01-%E5%AF%B9%E8%B1%A1%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.ipynb) |
| [02 类与对象](02-面向对象编程/02-类与对象.ipynb) | 类、实例、属性与方法 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/02-%E7%B1%BB%E4%B8%8E%E5%AF%B9%E8%B1%A1.ipynb) |
| [03 实例化与属性](02-面向对象编程/03-实例化与属性.ipynb) | self、__init__ 与多项式练习 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/03-%E5%AE%9E%E4%BE%8B%E5%8C%96%E4%B8%8E%E5%B1%9E%E6%80%A7.ipynb) |
| [04 继承与方法重写及super](02-面向对象编程/04-继承与方法重写及super.ipynb) | 用学生与研究生理解继承 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/04-%E7%BB%A7%E6%89%BF%E4%B8%8E%E6%96%B9%E6%B3%95%E9%87%8D%E5%86%99%E5%8F%8Asuper.ipynb) |
| [05 多态封装与组合](02-面向对象编程/05-多态封装与组合.ipynb) | 用线性层和梯度下降练习组合 | [Colab](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/01-Python/02-%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E7%BC%96%E7%A8%8B/05-%E5%A4%9A%E6%80%81%E5%B0%81%E8%A3%85%E4%B8%8E%E7%BB%84%E5%90%88.ipynb) |
