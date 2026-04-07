# Python 科学计算项目集合

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/python-science-projects.svg)](https://github.com/YOUR_USERNAME/python-science-projects/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/python-science-projects.svg)](https://github.com/YOUR_USERNAME/python-science-projects/network)

这个仓库包含多个 Python 项目，涵盖从基础编程到量子化学计算的各个领域。适合初学者学习 Python 编程和科学计算概念。

## 📦 项目列表

### 🎮 猜数字游戏 (main.py)
一个简单的命令行和图形界面游戏，用于测试 Python 环境安装。

### 🔬 Hartree-Fock 量子化学计算 (hartree_fock.py)
简化的量子化学程序，实现水分子 (H₂O) 的 Hartree-Fock 自洽场计算。

## 🚀 快速开始

### 环境要求
- Python 3.8 或更高版本
- NumPy (用于科学计算)

### 安装依赖
```bash
pip install numpy
```

### 克隆项目
```bash
git clone https://github.com/your-username/python-science-projects.git
cd python-science-projects
```

### 运行项目

#### 猜数字游戏
```bash
python main.py
```

#### Hartree-Fock 计算
```bash
python hartree_fock.py
```

#### 运行测试
```bash
python test_hf.py
```

## 📊 Hartree-Fock 计算详情

### 计算参数
- **分子**: 水 (H₂O)
- **基组**: STO-3G (7 个基函数)
- **电子数**: 10 个 (5 对)
- **方法**: 限制性 Hartree-Fock (RHF)

### 预期结果
- **总能量**: ≈ -106.7 Hartree
- **收敛**: 通常在 6-8 次 SCF 迭代内收敛
- **轨道**: 5 个占据轨道 + 2 个空轨道

### 技术实现
- **积分计算**: 预计算的单电子和两电子积分
- **SCF 算法**: 密度矩阵更新和能量收敛
- **矩阵运算**: 使用 NumPy 进行线性代数计算

## 📚 学习资源

### 推荐学习路径
1. **Python 基础**: 运行猜数字游戏，熟悉 Python 语法
2. **科学计算**: 学习 NumPy 数组操作
3. **量子化学**: 理解 Hartree-Fock 方法的基本原理
4. **数值方法**: 探索 SCF 迭代和收敛准则

### 相关概念
- Hartree-Fock 理论
- 分子轨道理论
- 自洽场方法
- 高斯基函数
- 积分计算

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

## 项目 1: 猜数字游戏 (main.py)

## 项目 1: 猜数字游戏 (main.py)

这是一个简单的命令行和图形界面 Python 小项目，用于测试 Python 安装和运行是否正常。

### 运行方式

1. 打开命令行
2. 进入项目目录：`cd /d E:\py`
3. 运行程序：`python main.py`

程序会打开一个简单的图形界面（GUI），如果 Tkinter 无法使用，会自动回退到命令行模式。

### 功能说明

- 程序会随机选择一个 1-100 之间的数字
- 你可以反复输入猜测数字
- 程序会告诉你"太大了"、"太小了"或"猜对了"
- 猜对后程序会显示你用了多少次猜测

## 项目 2: Hartree-Fock 计算 (hartree_fock.py)

这是一个简化的量子化学 Hartree-Fock 计算程序，用于计算水分子 (H2O) 的电子结构。

### 背景知识

Hartree-Fock (HF) 方法是量子化学中的基础方法，用于近似求解多电子体系的薛定谔方程。它采用平均场近似，将电子间的相互作用简化为每个电子在其他电子平均场中的运动。

### 程序特点

- 使用 STO-3G 最小基组 (Slater-Type Orbital with 3 Gaussians)
- 闭壳层限制性 Hartree-Fock (RHF) 方法
- 水分子几何: O-H 键长 0.958 Å, H-O-H 角 104.5°
- 7 个基函数，10 个电子，5 个占据轨道

### 运行方式

#### 方法 1: 命令行运行 (推荐)
```bash
cd /d E:\py
python hartree_fock.py
```

#### 方法 2: 双击运行批处理文件
双击 `run_hf.bat` 文件即可运行程序并查看输出。

#### 方法 3: 直接双击 Python 文件
现在程序已经添加了暂停功能，双击 `hartree_fock.py` 也可以运行（但需要确保文件关联正确）。

### 测试程序运行方式

#### 命令行运行
```bash
python test_hf.py
```

#### 批处理文件
双击 `run_test.bat` 文件运行测试。

### 输出说明

- SCF 迭代过程和能量收敛
- 最终总能量 (单位: Hartree)
- 占据轨道能量

### 技术细节

程序包含以下核心组件:
- **积分数据**: 重叠矩阵 S、动能矩阵 T、核吸引矩阵 V、两电子积分 ERI
- **SCF 循环**: 自洽场迭代求解 Fock 方程
- **密度矩阵**: 从分子轨道系数构建电子密度
- **能量计算**: 根据密度矩阵计算总能量

### 学习价值

这个程序展示了量子化学计算的基本流程:
1. 定义分子几何和基组
2. 计算单电子和两电子积分
3. 构建和对角化 Fock 矩阵
4. 迭代到自洽收敛
5. 分析结果 (轨道能量、总能量等)

### 注意事项

- 这是一个教学简化版本，实际量子化学软件使用更复杂的算法
- 积分数据是从专业软件 (PySCF) 预计算得到的
- 收敛标准和精度适合教学目的
