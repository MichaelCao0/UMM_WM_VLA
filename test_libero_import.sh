#!/bin/bash
# 测试 LIBERO 导入

echo "测试 LIBERO 导入..."
echo ""

# 使用 openvla 环境的 Python
PYTHON=/map-vepfs/miniconda3/envs/openvla/bin/python

echo "1. 检查顶层 __init__.py 是否存在:"
if [ -f "/map-vepfs/chenyue/RynnVLA-002/LIBERO/libero/__init__.py" ]; then
    echo "   ✓ 存在"
else
    echo "   ✗ 不存在"
    exit 1
fi

echo ""
echo "2. 重新安装 LIBERO:"
cd /map-vepfs/chenyue/RynnVLA-002/LIBERO
$PYTHON -m pip uninstall -y libero
$PYTHON -m pip install -e .

echo ""
echo "3. 测试导入:"
$PYTHON -c "import libero; print('✓ import libero 成功')" || {
    echo "✗ import libero 失败"
    exit 1
}

$PYTHON -c "from libero.libero import benchmark; print('✓ from libero.libero import benchmark 成功')" || {
    echo "✗ from libero.libero import benchmark 失败"
    exit 1
}

echo ""
echo "=========================================="
echo "所有测试通过！"
echo "=========================================="

