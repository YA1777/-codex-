#!/bin/bash
# 露露统一启动器 - macOS/Linux

echo "========================================"
echo "露露统一启动器"
echo "========================================"
echo ""
echo "请选择要启动的 AI："
echo "  1. 只启动 Codex"
echo "  2. 只启动 Claude Code"
echo "  3. 同时启动 Codex 和 Claude Code（推荐）"
echo "  4. 查看当前状态"
echo "  5. 测试模式（不实际写入）"
echo ""
read -p "请输入选项（1-5）：" choice

case $choice in
    1)
        python3 core/start_all.py --codex
        ;;
    2)
        python3 core/start_all.py --claude
        ;;
    3)
        python3 core/start_all.py --codex --claude
        ;;
    4)
        python3 core/start_all.py --status
        ;;
    5)
        python3 core/start_all.py --codex --claude --dry-run
        ;;
    *)
        echo "无效选项！"
        exit 1
        ;;
esac

echo ""
echo "按任意键继续..."
read -n 1
