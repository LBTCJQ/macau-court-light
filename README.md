# 澳门国际中心｜固定视图下的材质与光照
陈佳谦 · macau-court-light · B3.0

## 任务与设计范围
以同一组塔楼、两层裙楼和三对人物为参照，比较浅白表皮、通透玻璃、细银框在日光及浅色暮光的表现。只作方案沟通，不复原建筑现状，不提供照度、尺寸、客流或施工结论。

## 依赖与调用
Python 3.12，python -m pip install -r requirements.txt。另需可读取本地技能、调用带参考图的 image_gen.imagegen 并保存文件的 Agent 环境。此次为 Codex 内置图像工具，模型版本和种子未返回。账户可能受额度、费用和可用性限制。单跑 Python 不会生成图片，不需提交密钥。没有该工具时应停止，不能用其他图代替。
打开本仓库根目录，在新对话中显式选择技能并录屏。可复制以下请求。

> 使用 $macau-court-light。输入 examples/input/street.png，图种 street，day，简报 examples/input/material.txt，编号 own01。执行预检和真实图像转换，保存 examples/output/own01.png，报告路径和 SHA-256，打开后检查裙楼、塔楼间距与人物。

> 使用 $macau-court-light。保留同一底图及简报，改为 dusk，编号 own02，--style examples/output/own01.png 只参照材质。保存、核对并对照日景。

> 使用 $macau-court-light。图种 street，day，材料简报 examples/input/material.txt，编号 own03。故意不提供输入视图。请说明缺项，不生成文件。

自动发现不成功时显式指定 .agents/skills/macau-court-light/SKILL.md，并记录未自动发现。查看 tests/*-result.json 中的 command 及对应 request.json 可重建任何请求，改用新编号。把 prompt 原文和 refs 按顺序传给工具，复制其返回的 PNG，不作后期重绘。逐张记录实际工具、时间、图像路径与判断。相同请求会有随机差异。

## 强制视觉检查
第二参考 context.png 是周边建筑平面索引，第三参考可选，只传材质。clearance.json 只含六个点和建筑层低层包围盒，最小安全半径为 0.45 m。四张用户提供的视觉参考仅提取风格特征，作者与许可未核实，原图不上传。
运行 python .agents/skills/macau-court-light/scripts/gate.py own01 --template，在 tests/own01-qa.json 逐项填入判定与理由。full 对照全景，detail 放大每组人物与接缝，cross 对照底图及其他图种。运行同一命令去掉 --template。返回 0 为可见范围通过，3 为待核，4 为失败，1 为记录缺失或失效。REVIEW 图不得当作几何检验通过。明确偏差用 --refine 针对性重试，旧图和失败原因必须留存。程序不能自行识别肢体或透视错误，必须由 Agent 或人查看真实图像。对新增记录沿用 T1 JSON 字段，或另存于 tests/student。
## 查看与核验
直接用浏览器打开 index.html 对照底图与输出，无需联网。运行 python tests/verify.py 核对本地记录及文件，一致只表示归档未变。原始日志时间为 UTC，本地日期 2026-12-07。结果 JSON 为编排程序记录，保留工具返回文件名，移去本机路径，不是平台签名凭证。早期 B1.0 归档曾因路径解析失败重复制原图。B2.0 和 B3.0 使用修正后的复制流程。
T3 运行 python .agents/skills/macau-court-light/scripts/prepare.py --view street --light day --brief examples/input/material.txt --id T3。预期退出 2，不调用图像工具。

## 来源、许可和责任
输入来自陈佳谦文件夹的模型.3dm。原件 SHA-256 为 81d21fe7f2b39b211f8ca9b82f2e80e5a6be3a501b79ac747c21dd6f5470c4e4。建筑层按“澳門國際中心”前缀提取 326 个对象、27,608 个三角面。固定图由本地脚本投影 Rhino 网格，非原生视口截屏。前三图来自前期 A 路线体量图，临街图使用同一网格另设相机。复测从 PNG 开始，不含原 3dm、照片或其他项目网格。图像与模型分享权须持有人确认，无开放许可声明。
底图人物高 1.70 m，脚底 Z=0。生成图不保证精确比例、落点、层数和材料连续性。绿化、商铺、室内、雨景与照明均为设想。
Codex 协助设计、编写、按路径调用、检查和排版。本人须审核规则并亲自运行，现有记录不替代学生操作或教师独立复现。编写辅助为 Codex 自带 skill-creator 与 imagegen，未复制第三方 Skill。结构参考课程任务书、学生指南和 AIHero 指南，以及 https://agentskills.io/specification 。Pillow（https://python-pillow.org，HPND 系列许可）只用于文件校验。底图阶段使用 rhino3dm（MIT）和 NumPy（BSD-3-Clause）。
## 视觉验收补充
默认只在街缘放少量树，近景尽量不超过一辆主要车辆，不遮入口。实际复跑请把这项约束写入 --refine。人物比例纳入 full.people 与 cross.people。正立面比较人高/裙楼高，底图约 1.70/8=0.21。透视按同深度门窗与近远递减判读，俯视检查头肩投影。E1 至 E3 的比例是视觉估算，不能作实测。tests/details 每条横排由三处 300×140 原像素裁片拼接，拼接处不是原图接缝。
tests/step1–4.png 是真实日志回放页的截图，并非现场录屏。tests/original-check.txt 为封装前与图像工具原文件逐项核对 SHA-256 的结果。推荐比较 T1、T2、A2、P2。E3 仅供立面气氛比较，E1 撤出。
