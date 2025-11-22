# LIBERO 安装问题解决指南

## 问题描述

在 `openvla` 环境中无法导入 `libero` 模块，出现 `ModuleNotFoundError: No module named 'libero'` 错误。

## 问题原因

可能的原因包括：

1. **LIBERO 未正确安装到 openvla 环境**
   - 安装时使用了错误的 Python 环境
   - 安装过程中出现错误但未注意到

2. **LIBERO 安装路径问题**
   - LIBERO 需要以可编辑模式（`-e`）安装
   - 安装后需要验证导入路径

3. **Python 路径问题**
   - 当前 Python 环境与安装时的环境不一致

## 解决方案

### 方法 1: 使用安装脚本（推荐）

```bash
# 1. 激活 openvla 环境
conda activate openvla

# 2. 运行安装脚本
cd /map-vepfs/chenyue/RynnVLA-002
bash install_libero.sh
```

### 方法 2: 手动安装

```bash
# 1. 激活 openvla 环境
conda activate openvla

# 2. 确认当前 Python 环境
which python
# 应该显示: /map-vepfs/miniconda3/envs/openvla/bin/python

# 3. 进入 LIBERO 目录
cd /map-vepfs/chenyue/RynnVLA-002/LIBERO

# 4. 卸载旧版本（如果存在）
pip uninstall -y libero

# 5. 以可编辑模式安装
pip install -e .

# 6. 验证安装
python -c "import libero; from libero.libero import benchmark; print('安装成功！')"
```

### 方法 3: 使用诊断脚本检查问题

```bash
# 1. 激活 openvla 环境
conda activate openvla

# 2. 运行诊断脚本
cd /map-vepfs/chenyue/RynnVLA-002
python check_libero.py
```

诊断脚本会检查：
- Python 环境信息
- libero 模块导入状态
- LIBERO 目录结构
- pip 安装状态

## 验证安装

安装完成后，运行以下命令验证：

```bash
conda activate openvla
python -c "import libero; print('✓ libero 导入成功')"
python -c "from libero.libero import benchmark; print('✓ benchmark 导入成功')"
```

## 常见问题

### Q1: 安装后仍然无法导入

**检查项：**
1. 确认当前使用的 Python 是 openvla 环境的 Python
   ```bash
   which python
   # 应该显示: .../envs/openvla/bin/python
   ```

2. 检查 pip 安装的包
   ```bash
   pip show libero
   ```

3. 检查 Python 路径
   ```bash
   python -c "import sys; print('\n'.join(sys.path))"
   ```

### Q2: 导入时出现其他错误

如果导入 `libero` 成功，但导入 `libero.libero.benchmark` 失败，可能是：
- LIBERO 目录结构不完整
- 缺少依赖包（检查 `LIBERO/requirements.txt`）

### Q3: 多个 Python 环境混淆

如果系统中有多个 Python 环境，确保：
1. 使用 `conda activate openvla` 激活环境
2. 使用 `which python` 确认 Python 路径
3. 使用 `pip install` 而不是 `python -m pip install`（除非明确指定）

## 安装后的目录结构

正确安装后，LIBERO 应该有以下结构：

```
LIBERO/
├── setup.py
├── libero/
│   ├── __init__.py
│   ├── libero/
│   │   ├── __init__.py
│   │   ├── benchmark/
│   │   │   └── __init__.py
│   │   └── ...
│   └── ...
└── ...
```

## 相关文件

- `install_libero.sh` - 自动安装脚本
- `check_libero.py` - 诊断脚本
- `LIBERO/setup.py` - LIBERO 安装配置
- `LIBERO/requirements.txt` - LIBERO 依赖

## 注意事项

1. **必须使用可编辑模式安装**：`pip install -e .` 而不是 `pip install .`
2. **确保在正确的环境中安装**：安装前先激活 `conda activate openvla`
3. **LIBERO 依赖**：确保已安装 LIBERO 的所有依赖（见 `LIBERO/requirements.txt`）

