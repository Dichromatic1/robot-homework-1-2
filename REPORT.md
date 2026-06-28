# 作业1.2：终端优化与仿真器避障功能

## 一、终端优化：修改 `.bashrc` 并设置 alias

本次在 `~/.bashrc` 末尾追加了如下区块：

```bash
# >>> robot_homework_aliases >>>
alias c='clear'
alias ..='cd ..'
alias py='python3'
alias gs='git status'
alias ga='git add'
alias gc='git commit'
alias gp='git push'
alias rosj='source /opt/ros/jazzy/setup.bash'
# <<< robot_homework_aliases <<<
```

同样内容也保存到了：

```text
bashrc_aliases.sh
```

### alias 原理说明

`alias` 是 shell 提供的命令别名机制，可以把较长或常用的命令替换为短命令。例如：

```bash
alias gs='git status'
```

执行 `gs` 时，shell 会在真正执行命令前把它展开为 `git status`。把 alias 写入 `~/.bashrc` 后，每次打开新的 Bash 终端都会自动加载这些别名，从而提升终端操作效率。

### 验证结果

验证命令：

```bash
bash --rcfile ~/.bashrc -i -c "alias c; alias py; alias gs; alias ga; alias gc; alias gp; alias rosj"
```

运行结果已保存：

- 文本日志：`evidence/bashrc_alias_verification_log.txt`
- 截图式证据：`evidence/bashrc_alias_verification_screenshot.png`

## 二、避障功能开发

代码位于：

```text
code/obstacle_avoidance_simulator.py
```

相较作业 1.1 的基础仿真器，本次新增：

1. `obstacle_pos` 变量，表示障碍物坐标。
2. `detect_obstacle()` 函数，检测下一步是否会撞上障碍物。
3. 自动停止逻辑，检测到障碍物后将 `running` 置为 `False`。
4. 警告日志，输出 `[WARN] Obstacle detected ...`。
5. 可视化输出函数 `render()`，使用字符地图显示机器人、障碍物和路径。

核心逻辑：

```python
next_pos = self.next_position(direction)
if self.detect_obstacle(next_pos):
    print(f"[WARN] Obstacle detected at {next_pos}; emergency stop activated.")
    self.running = False
    self.render()
    return
```

字符地图符号说明：

| 符号 | 含义 |
| --- | --- |
| `R` | 当前机器人位置 |
| `X` | 障碍物位置 |
| `*` | 已走过路径 |
| `.` | 空白区域 |

## 三、运行结果

运行命令：

```bash
python3 code/obstacle_avoidance_simulator.py
```

运行过程中，机器人从 `(0, 0)` 出发，障碍物设置为 `(2, 3)`。当机器人移动到 `(1, 3)` 后，下一步将到达 `(2, 3)`，程序检测到障碍物并自动停止，输出警告日志：

```text
[WARN] Obstacle detected at (2, 3); emergency stop activated.
```

运行结果已保存：

- 文本日志：`evidence/obstacle_simulator_terminal_log.txt`
- 截图式证据：`evidence/obstacle_simulator_screenshot.png`

## 四、版本控制

本目录已初始化 Git 仓库，代码和报告可提交到 Gitee/GitHub。提交后将仓库地址填写到课程页面即可。

## 五、总结

本次作业完成了终端 alias 优化和仿真器避障功能扩展。alias 提高了常用命令输入效率；避障逻辑则体现了机器人控制中“预测下一状态、检测风险、触发停止”的基本安全思路。
