# Python 学习笔记 · Colab 交互版

点击下表中的 **Open in Colab** 即可打开对应笔记。也可以在 Colab 的「文件 → 上传笔记本」中选择解压后的单份 .ipynb。每讲可独立打开，建议从第一个单元格顺序运行。按 Shift + Enter 运行并继续。

- 输入示例预填了数据，取消 input 所在行的注释即可手动输入。
- 错误实验会捕获预期异常。部分原始回溯保留在实验后，版本不同可能导致提示略有差异。
- 环境路径取决于当前解释器。Windows 和 Git 命令仅供本地参考。运行示例使用 Python 3.10+ 和 NumPy。
- 章节链接供保留目录结构的仓库使用。单独上传时，可按文件名打开下一讲。

## 学习导航与环境

| 笔记 | 在线运行 |
|---|---|
| [00地图](00%E5%9C%B0%E5%9B%BE.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/00%E5%9C%B0%E5%9B%BE.ipynb) |
| [001Python 本机状态](001Python%20%E6%9C%AC%E6%9C%BA%E7%8A%B6%E6%80%81.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/001Python%20%E6%9C%AC%E6%9C%BA%E7%8A%B6%E6%80%81.ipynb) |

## Python 基础

| 笔记 | 在线运行 |
|---|---|
| [01命令行和IDE](01%E5%91%BD%E4%BB%A4%E8%A1%8C%E5%92%8CIDE.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/01%E5%91%BD%E4%BB%A4%E8%A1%8C%E5%92%8CIDE.ipynb) |
| [02输入和输出和变量](02%E8%BE%93%E5%85%A5%E5%92%8C%E8%BE%93%E5%87%BA%E5%92%8C%E5%8F%98%E9%87%8F.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/02%E8%BE%93%E5%85%A5%E5%92%8C%E8%BE%93%E5%87%BA%E5%92%8C%E5%8F%98%E9%87%8F.ipynb) |
| [03数据存储和编码](03%E6%95%B0%E6%8D%AE%E5%AD%98%E5%82%A8%E5%92%8C%E7%BC%96%E7%A0%81.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/03%E6%95%B0%E6%8D%AE%E5%AD%98%E5%82%A8%E5%92%8C%E7%BC%96%E7%A0%81.ipynb) |
| [04数据类型，变量](04%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B%EF%BC%8C%E5%8F%98%E9%87%8F.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/04%E6%95%B0%E6%8D%AE%E7%B1%BB%E5%9E%8B%EF%BC%8C%E5%8F%98%E9%87%8F.ipynb) |
| [05Python的字符串](05Python%E7%9A%84%E5%AD%97%E7%AC%A6%E4%B8%B2.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/05Python%E7%9A%84%E5%AD%97%E7%AC%A6%E4%B8%B2.ipynb) |
| [06-list和tuple](06-list%E5%92%8Ctuple.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/06-list%E5%92%8Ctuple.ipynb) |
| [07条件判断](07%E6%9D%A1%E4%BB%B6%E5%88%A4%E6%96%AD.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/07%E6%9D%A1%E4%BB%B6%E5%88%A4%E6%96%AD.ipynb) |
| [08循环](08%E5%BE%AA%E7%8E%AF.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/08%E5%BE%AA%E7%8E%AF.ipynb) |
| [09 dict和set](09%20dict%E5%92%8Cset.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/09%20dict%E5%92%8Cset.ipynb) |
| [10 函数](10%20%E5%87%BD%E6%95%B0.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/10%20%E5%87%BD%E6%95%B0.ipynb) |
| [11参数](11%E5%8F%82%E6%95%B0.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/11%E5%8F%82%E6%95%B0.ipynb) |
| [12递归函数](12%E9%80%92%E5%BD%92%E5%87%BD%E6%95%B0.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/12%E9%80%92%E5%BD%92%E5%87%BD%E6%95%B0.ipynb) |
| [13切片](13%E5%88%87%E7%89%87.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/13%E5%88%87%E7%89%87.ipynb) |

## 附录

| 笔记 | 在线运行 |
|---|---|
| [A 从零建立一个Python项目](%E9%99%84%E5%BD%95/A%20%E4%BB%8E%E9%9B%B6%E5%BB%BA%E7%AB%8B%E4%B8%80%E4%B8%AAPython%E9%A1%B9%E7%9B%AE.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/%E9%99%84%E5%BD%95/A%20%E4%BB%8E%E9%9B%B6%E5%BB%BA%E7%AB%8B%E4%B8%80%E4%B8%AAPython%E9%A1%B9%E7%9B%AE.ipynb) |
| [B Python环境原理总图](%E9%99%84%E5%BD%95/B%20Python%E7%8E%AF%E5%A2%83%E5%8E%9F%E7%90%86%E6%80%BB%E5%9B%BE.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/%E9%99%84%E5%BD%95/B%20Python%E7%8E%AF%E5%A2%83%E5%8E%9F%E7%90%86%E6%80%BB%E5%9B%BE.ipynb) |
| [C Python程序是如何运行的](%E9%99%84%E5%BD%95/C%20Python%E7%A8%8B%E5%BA%8F%E6%98%AF%E5%A6%82%E4%BD%95%E8%BF%90%E8%A1%8C%E7%9A%84.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cauchy710/python-pytorch-learning/blob/main/Python%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0_Colab%E4%BA%A4%E4%BA%92%E7%89%88/%E9%99%84%E5%BD%95/C%20Python%E7%A8%8B%E5%BA%8F%E6%98%AF%E5%A6%82%E4%BD%95%E8%BF%90%E8%A1%8C%E7%9A%84.ipynb) |
