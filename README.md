# 小车迷宫：SARSA 与 Q-Learning

用一个很小的网格迷宫演示两种强化学习算法。运行后先看一道手算题，再看训练后的路线。项目适合刚开始学强化学习的读者。

## 运行

安装 Python 3 后，在这个仓库的目录里运行下方命令。程序只用 Python 标准库。

```sh
python maze_rl.py
```

也可以只运行一种算法，或修改训练次数和随机种子。

```sh
python maze_rl.py --algorithm sarsa --episodes 1500 --seed 42
python maze_rl.py --algorithm q-learning --episodes 1500 --seed 42
```

## 怎么读输出

手算题中，小车走到岔路口，直行估值为 6，实际选中的绕行估值为 2。即时奖励为 0，折扣因子为 0.9，学习率为 0.5，旧 Q 值为 3。

| 算法 | 更新目标用的估值 | 更新目标 | 新 Q 值 |
| --- | --- | ---: | ---: |
| SARSA | 实际选中的绕行，2 | 1.8 | 2.4 |
| Q-Learning | 候选动作中的最大值，6 | 5.4 | 4.2 |

随后程序在下方迷宫里分别训练。S 是起点，G 是终点，井号是墙，小数点是可以通行的格子。运行结果用星号标出学到的贪心路线。

```text
S . . . G
# . # # .
# . . . .
```

只有进入终点才得到 10 分，其他移动奖励为 0。训练时会随机探索。这个迷宫里，两种算法都可以学到同一条最短路线，差异体现在更新目标的取值上。

## 参考

Sutton 与 Barto 的《Reinforcement Learning: An Introduction》第 2 版，第 6.4 和 6.5 节介绍了两种算法。[出版社页面](https://mitpress.mit.edu/9780262039246/reinforcement-learning/)

## 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE)。
