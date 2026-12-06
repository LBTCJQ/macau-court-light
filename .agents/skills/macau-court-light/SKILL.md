---
name: macau-court-light
description: 从澳门国际中心固定视图生成含街区环境的建筑效果图，按投影补天空，逐轮检查人物、背景、建筑。用于光照和材质方案比较。
---

# 澳门国际中心 · B3.0

1. 先预检。显式报告本技能路径。按示例指定底图、图种、光照、材料和新编号。prepare.py 检查人物安全圈与低层建筑包围盒。缺项、碰撞、重名或无图像工具就停止。
2. 锁定主楼。采用浅白、细框、通透店面和低反差天光。第一参考控制相机、裙楼转角和塔楼排布。第二参考 context.png 控制周边方位。可用 --style 加第三参考继承材料。临街与立面补天空、邻楼和街道，俯视图补街区但不加地平线。
3. 实际出图。将预检 JSON 存至 tests/编号-request.json，按 refs 顺序与 prompt 原文调用 image_gen.imagegen。原样另存至 out，记录工具、时间、路径和 SHA-256。未返回文件不得报成功。
4. 逐图检查。先对照底图看全景，再按原像素逐组放大人物、街道接缝和塔楼边缘，最后跨图复核。每轮分别记录人物、背景、建筑。检查脚底、肢体与墙树车交叠、地平线与消失点、遮挡、塔楼数量、轮廓及表皮轻重。不可见或无法判断必须记 REVIEW。
5. 执行 scripts/gate.py。按其模板保存九项判断和理由，绑定输出哈希。缺项不放行。出现 FAIL，保留旧图，用 --refine 针对偏差另存并重查，最多两次。仍失败则撤出推荐图。REVIEW 只作候选。全 PASS 也仅表示二维可见范围通过，不能保证三维无穿模。

```sh
python .agents/skills/macau-court-light/scripts/prepare.py --input examples/input/street.png --view street --light dusk --brief examples/input/material.txt --id own01
python .agents/skills/macau-court-light/scripts/gate.py own01 --template
python .agents/skills/macau-court-light/scripts/gate.py own01
```
