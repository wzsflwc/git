"""项目统一命令入口。

真正的命令实现位于 rag_core.cli。这个文件只负责启动，保持得越薄越好。
"""

from rag_core.cli import main

if __name__ == "__main__":
    main()
