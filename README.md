# 澳门国际中心｜固定视图下的材质与光照
陈佳谦 · macau-court-light · B3.0

## 任务与设计范围
以同一组塔楼、两层裙楼和三对人物为参照，比较浅白表皮、通透玻璃、细银框在日光及浅色暮光的表现。

## 环境
Python 3.12，python -m pip install -r requirements.txt。另需具备本地图像输入和 image_gen.imagegen 调用权限的 Agent 环境。Python 仅执行预检与核验。

打开本仓库根目录，在新对话中显式选择技能并录屏。可复制以下请求。

> 使用 $macau-court-light。输入 examples/input/street.png，图种 street，day，简报 examples/input/material.txt，编号 own01。执行预检和真实图像转换，保存 examples/output/own01.png，报告路径和 SHA-256，打开后检查裙楼、塔楼间距与人物。

> 使用 $macau-court-light。保留同一底图及简报，改为 dusk，编号 own02，--style examples/output/own01.png 只参照材质。保存、核对并对照日景。

> 使用 $macau-court-light。图种 street，day，材料简报 examples/input/material.txt，编号 own03。故意不提供输入视图。请说明缺项，不生成文件。

自动发现不成功时显式指定 .agents/skills/macau-court-light/SKILL.md，并记录未自动发现。查看 tests/*-result.json 中的 command 及对应 request.json 可重建任何请求，改用新编号。把 prompt 原文和 refs 按顺序传给工具，复制其返回的 PNG，不作后期重绘。逐张记录实际工具、时间、图像路径与判断。相同请求会有随机差异。

## 强制视觉检查
第二参考 context.png 是周边建筑平面索引，第三参考可选，只传材质。clearance.json 只含六个点和建筑层低层包围盒，最小安全半径为 0.45 m。
运行 python .agents/skills/macau-court-light/scripts/gate.py own01 --template，在 tests/own01-qa.json 逐项填入判定与理由。full 对照全景，detail 放大每组人物与接缝，cross 对照底图及其他图种。运行同一命令去掉 --template。返回 0 为可见范围通过，3 为待核，4 为失败，1 为记录缺失或失效。REVIEW 图不得当作几何检验通过。明确偏差用 --refine 针对性重试，旧图和失败原因必须留存。程序不能自行识别肢体或透视错误，必须由 Agent 或人查看真实图像。对新增记录沿用 T1 JSON 字段，或另存于 tests/student。
## 查看与核验
直接用浏览器打开 index.html 对照底图与输出，无需联网。运行 python tests/verify.py 核对本地记录及文件，一致只表示归档未变。原始日志时间为 UTC，本地日期 2026-12-07。结果 JSON 为编排程序记录，保留工具返回文件名，移去本机路径，不是平台签名凭证。早期 B1.0 归档曾因路径解析失败重复制原图。B2.0 和 B3.0 使用修正后的复制流程。
T3 运行 python .agents/skills/macau-court-light/scripts/prepare.py --view street --light day --brief examples/input/material.txt --id T3。预期退出 2，不调用图像工具。

## 来源与用途
陈佳谦提供模型。底图由 01 建筑层中的澳门国际中心网格投影而来，复测从 PNG 开始。Codex 协助编写、按路径调用并复核。辅助工具为 skill-creator 和 imagegen。Pillow（HPND 系列许可）负责文件校验。底图提取使用 rhino3dm（MIT）和 NumPy（BSD-3-Clause）。结构参照课程资料与 https://agentskills.io/specification 。

[逐图复核](tests/final-review.md) · [适用限制、授权与注意事项](说明与注意事项.md)

