#!/bin/bash
# 露露统一卸载器 - macOS/Linux

echo "========================================"
echo "露露统一卸载器"
echo "========================================"
echo ""
echo "请选择要卸载的 AI："
echo "  1. 只卸载 Codex"
echo "  2. 只卸载 Claude Code"
echo "  3. 同时卸载 Codex 和 Claude Code"
echo "  4. 取消"
echo ""
read -p "请输入选项（1-4）：" choice

case $choice in
    1)
        python3 core/uninstall_all.py --codex
        ;;
    2)
        python3 core/uninstall_all.py --claude
        ;;
    3)
        python3 core/uninstall_all.py --codex --claude
        ;;
    4)
        echo "已取消卸载"
        exit 0
        ;;
    *)
        echo "无效选项！"
        exit 1
        ;;
esac

echo ""
echo "按任意键继续..."
read -n 1
