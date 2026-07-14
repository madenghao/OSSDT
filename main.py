#!/usr/bin/env python3
"""
程序入口：允许用户多次输入两个字符串，调用 similarity_model 模块的
jaccard_similarity(str1, str2) 计算 Jaccard 相似度。
输入第一条字符串为 "-1" 时停止程序。
"""

import sys
from similarity_model import jaccard_similarity  # 假设已有该模块


def main() -> None:
    """
    主循环：提示用户输入，计算并输出 Jaccard 相似度。
    输入 "-1" 作为第一条字符串时优雅退出。
    """
    print("=== Jaccard 相似度计算器 ===")
    print("输入第一条字符串为 '-1' 后按回车退出程序。\n")

    while True:
        try:
            # 获取第一个字符串
            str1 = input("请输入第一个字符串: ").strip()
            if str1 == "-1":
                print("程序结束。")
                break

            # 获取第二个字符串
            str2 = input("请输入第二个字符串: ").strip()
            if str2 == "-1":
                print("程序结束。")
                break

            # 空字符串检查（空字符串的 Jaccard 相似度有意义，但可给出警告）
            if not str1 and not str2:
                print("警告：两个字符串均为空，相似度定义为 1.0（或视实现而定）。")
            elif not str1 or not str2:
                print("警告：其中一个字符串为空，Jaccard 相似度将为 0.0。")

            # 计算相似度
            similarity = jaccard_similarity(str1, str2)
            print(f"Jaccard 相似度: {similarity:.4f}\n")

        except KeyboardInterrupt:
            # 处理 Ctrl+C 中断
            print("\n用户中断，程序退出。")
            sys.exit(0)
        except Exception as e:
            # 捕获其他异常（如模块导入失败、计算错误等）
            print(f"发生错误: {e}\n请重试。", file=sys.stderr)


if __name__ == "__main__":
    main()