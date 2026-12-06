# B4.0 本人发起复测

[运行与修订](student/run.md) · [本人意见](student/陈佳谦.md)

# B3.0 测试与修订　2026-12-07（UTC+8）

Codex 显式读取 .agents/skills/macau-court-light/SKILL.md 后运行。未验证自动发现、学生本人操作或教师复现。tests/skill-read.txt 为读取副本。

每个有效编号对应 request.json（输入、预检、哈希、完整提示词）、result.json（命令、工具、时间、原文件名和保存路径）、qa.json（九项观察）及 examples/output/编号.png。文件通过表示输出可读，画面是否适用另判。

## T1 临街日景

输入　examples/input/street.png + examples/input/context.png / day / material.txt

预期　沿裙楼向右看，保留三对人物、浅白表皮和邻楼。

结果　文件生成通过，examples/output/T1.png。画面判定为候选，待核。树影落在浅白墙面，玻璃店面向右延伸。三对行人由近及远，最近一对相对底图偏大。

## T2 临街暮景

输入　examples/input/street.png + examples/input/context.png + examples/output/T1.png / dusk / material.txt

预期　同一底图换淡桃暮光，附 T1 继承材质，控制人物和车树。

结果　文件生成通过，examples/output/T2.png。画面判定为候选，待核。天空转淡桃色，玻璃店面微亮。主要车辆减至一辆，近处行人略缩小。树位和远景仍有变化。

## A1 街区轴测

输入　examples/input/axo.png + examples/input/context.png / day / material.txt

预期　保留塔楼阵列和裙楼转角，以相同投影补周边。

结果　文件生成通过，examples/output/A1.png。画面判定为候选，待核。十二处屋顶机房可辨，前排五座塔楼沿街展开。周边道路补出了街角，人物相对楼层偏大。

## A2 轴测复跑

输入　examples/input/axo.png + examples/input/context.png + examples/output/A1.png / day / material.txt

预期　参照 A1 的材质缩小人物，保留十二座塔楼。

结果　文件生成通过，examples/output/A2.png。画面判定为候选，待核。前排五座、后方七座，裙楼右侧转角清楚。三对人物较初稿缩小。背景交叉口与邻楼立面属于补绘。

## P1 屋顶平面

输入　examples/input/plan.png + examples/input/context.png / day / material.txt

预期　沿 −Z 俯视，保留十二处屋顶和左上凹角。

结果　文件生成通过，examples/output/P1.png。画面判定为候选，待核。屋顶按三、四、五排列，L 形边界可读。三对人物却露出身体侧面，不能当作严格正投影。

## P2 屋顶平面复跑

输入　examples/input/plan.png + examples/input/context.png + examples/output/P1.png / day / material.txt

预期　沿用 P1 材质，把人物改成从上方看到的小点。

结果　文件生成通过，examples/output/P2.png。画面判定为候选，待核。十二处屋顶按三、四、五排列，左上凹角保留。六名行人变成俯视小点，局部屋顶缝隙仍与底图有差异。

## E1 立面初稿

输入　examples/input/elevation.png + examples/input/context.png / day / material.txt

预期　人高约为裙楼的 0.21 倍。

结果　文件生成通过，examples/output/E1.png。画面判定为未通过。三对人物清晰，但人高超过裙楼的一半，撤出推荐图。

## E2 立面复跑 1

输入　examples/input/elevation.png + examples/input/context.png / day / material.txt

预期　将人物压至远景，并减少前景车树。

结果　文件生成通过，examples/output/E2.png。画面判定为候选，待核。两侧小树和一辆车避开入口。人物缩小到裙楼高度约三分之一，仍偏大。

## E3 立面复跑 2

输入　examples/input/elevation.png + examples/input/context.png + examples/output/E2.png / day / material.txt

预期　附 E2 作材质参考，要求人物缩至原高度六成。

结果　文件生成通过，examples/output/E3.png。画面判定为候选，待核。保留两侧树和一辆小车。人物仍约为裙楼高度的三分之一，未达到 0.21，只作立面氛围候选。

## T3 与额外负例

预检命令见 README。省略 --input，预期停止，实际退出2，无图，通过。T3.txt 为原始报错。probe.py 在临时副本分别模拟缺审查、空判断、旧摘要和人物落进建筑框，结果见 probe.txt。

## 修订与限制

history/B1 与 history/B2 保存同一临街底图的早期结果、规则、简报和调用记录。B1 缺少邻楼，B2 补环境但视觉过重。B3 改为浅白细框和柔光，重新执行正常、变化及缺项测试。立面初稿人物过大，按同一底图复跑。各轮具体修正见请求中的 refine。FAIL 不进入推荐集。

门槛检查的是审查记录完整性和文件绑定。画面判读由 Codex 进行，不能证明隐藏部位、真实地点或三维碰撞。