#!/bin/bash
# LIBERO 安装脚本
# 使用方法: bash install_libero.sh

set -e

echo "=========================================="
echo "安装 LIBERO 到 openvla 环境"
echo "=========================================="

# 检查是否在 openvla 环境中
if [ -z "$CONDA_DEFAULT_ENV" ]; then
    echo "错误: 请先激活 conda 环境"
    echo "运行: conda activate openvla"
    exit 1
fi

if [ "$CONDA_DEFAULT_ENV" != "openvla" ]; then
    echo "警告: 当前环境是 $CONDA_DEFAULT_ENV，不是 openvla"
    echo "建议运行: conda activate openvla"
    read -p "是否继续? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "当前 Python: $(which python)"
echo "当前环境: $CONDA_DEFAULT_ENV"
echo ""

# 进入 LIBERO 目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIBERO_DIR="$SCRIPT_DIR/LIBERO"

if [ ! -d "$LIBERO_DIR" ]; then
    echo "错误: 找不到 LIBERO 目录: $LIBERO_DIR"
    exit 1
fi

echo "进入 LIBERO 目录: $LIBERO_DIR"
cd "$LIBERO_DIR"

# 卸载旧版本（如果存在）
echo ""
echo "卸载旧版本的 LIBERO..."
pip uninstall -y libero 2>/dev/null || true

# 安装 LIBERO
echo ""
echo "安装 LIBERO..."
pip install -e .

# 验证安装
echo ""
echo "验证安装..."
python -c "import libero; print('✓ libero 导入成功')" || {
    echo "✗ libero 导入失败"
    exit 1
}

python -c "from libero.libero import benchmark; print('✓ libero.libero.benchmark 导入成功')" || {
    echo "✗ libero.libero.benchmark 导入失败"
    exit 1
}

echo ""
echo "=========================================="
echo "LIBERO 安装成功！"
echo "=========================================="
echo ""
echo "验证命令:"
echo "  python -c 'import libero; from libero.libero import benchmark'"
echo ""

