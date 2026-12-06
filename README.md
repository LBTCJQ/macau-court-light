# 澳门国际中心的街面与天光
陈佳谦 · macau-court-light B4.0 · B 路线

[本人调用、选图与修改意见](tests/student/陈佳谦.md) · [本轮测试记录](tests/student/run.md) · [日暮和前景树对照](tests/student/compare.html) · [原始测试日志](tests/test-log.md)

## 设计与资料
陈佳谦本人建立 Rhino 模型，主要参考 Google Maps 可查看的地图资料和本人实地采样。选取 01 建筑层中名称以“澳門國際中心”开头的 326 个构件制作底图。四张风格参考由陈佳谦从个人积累的素材、小红书和哔哩哔哩内容中整理，提炼浅白表皮、细框、通透底层和低反差天光。
本人曾到访这里，对沿街业态感兴趣。本轮以玻璃店面在两种天光下的表现为观察对象，比较暖光和彩色天空，同时检验树冠是否遮住店面。

## 运行
Python 3.12，python -m pip install -r requirements.txt。需有带参考图的 image_gen.imagegen 和可读写本地文件的 Agent。以仓库为根目录，在对话中显式选中 $macau-court-light 或按路径读取 .agents/skills/macau-court-light/SKILL.md。可复制下面的口令。

> 使用 $macau-court-light，按 tests/CJ1-request.json 的参数执行，将编号改成 own01。调用图像工具，另存 PNG，填九项检查并运行 gate4.py。第二次只改 light 为 dusk，编号 own02，仍使用 examples/output/T1.png 作材质参考。第三次只省略 --input，编号 own03，保留报错。

prepare.py 只返回参数，实际出图由 Agent 依顺序传 refs 与 prompt 调用工具。将预检存入 tests/编号-request.json。新 PNG 在 examples/output。执行 gate4.py 编号 --template，填写 tests/编号-qa.json，立面另加 elevation_px，再执行 gate4.py 编号。返回 0 为可见检查通过，3 为限定用途，4 为未通过。预检或记录缺项时停止。新图使用新编号，按 CJ1 的结果格式保存执行记录。

## 检查归档
```sh
python tests/verify.py
python tests/student/recheck.py
python tests/probe.py
```
上述命令核对已存图、控制条件、比例阈值和异常处理。打开 index.html 看两轮图库。B3.0 源码按字节保存在 tests/history/B3-source.txt，旧 gate.py 保持原样。B4.0 的最终检查为 gate4.py，其哈希记录在 result.json。新旧运行均保留真实记录。

## 分工与来源
陈佳谦建模、整理视觉参考、发起本轮调用、确认比例规则并提出树冠修改。Codex 协助编写、执行、记录及量读。使用 skill-creator 与 imagegen。Pillow（HPND 系列许可）校验图像，底图阶段使用 rhino3dm（MIT）、NumPy（BSD-3-Clause）。规则组织参考课程资料和 https://agentskills.io/specification 。

[资料来源与许可、适用范围、使用注意事项](说明与注意事项.md)

[本人规则、原始答复与复核入口](tests/student/证据索引.md)
