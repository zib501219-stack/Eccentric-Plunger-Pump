# Eccentric Triplex Plunger Pump

用于证明 UG NX 类完整机械设计能力的偏心三柱塞泵项目：零件建模、可拆装总成、剖开展示、工程图/BOM、运动关系、干涉检查和加工工艺规划。

## Design baseline

- Three 40 mm plungers, 36 mm stroke, 220 rpm
- Theoretical flow 29.9 L/min; design flow about 25.4 L/min at 85% volumetric efficiency
- Design pressure 16 MPa
- Calculated hydraulic power 6.77 kW; 11 kW motor baseline
- Plunger force 20.1 kN per cylinder, 30.2 kN with 1.5 service factor

## Assembly content

Drive motor, sliding base, coupling and guard; cutaway crankcase; eccentric shaft, bearings, seals and three cams; three connecting rods/crossheads/plungers/packing sets; suction and discharge valves/manifolds; pulsation dampener; pressure gauge; lubrication module; skid and anchors.

The CAD and calculations are verified as a design package. Pressure, leakage, temperature rise and endurance remain prototype test items.

## 二维工程图 / 2D engineering drawings

- `drawings/总装图_Overall_Assembly.*`：A2 总装图，直接由详细 STEP 泵组生成三视图、明细栏与装配技术要求。
- `drawings/偏心轴_Eccentric_Shaft.*`、`柱塞缸套_Cylinder_Liner.*`、`柱塞_Plunger.*`：A3 关键零件图。
- `drawings/二维工程图册_2D_Engineering_Drawings.pdf`：四页合订图册。

标注采用中国大陆简体中文与 GB/T 常用机械制图术语，英文为辅助说明；每张图同时提供 DXF、PDF、PNG 和可重生成 Python 源文件。
