"""项目统一命令入口。

真正的命令实现位于 rag_core.cli。这个文件只负责启动，保持得越薄越好。
"""

from rag_core.cli import main

# 只有直接运行 main.py 时才启动 CLI，被其他模块导入时保持无副作用。
if __name__ == "__main__":
    main()
