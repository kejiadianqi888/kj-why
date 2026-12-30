# -*- coding: utf-8 -*-
"""正文生成：产品页 / 技术页 / 资讯页，中文 ≥1000 字，英文对应段落，按 key 哈希轮换模板。"""
import hashlib
import re

def _h(s):
    return int(hashlib.md5(str(s).encode("utf-8")).hexdigest()[:8], 16)

def _rot(seq, key):
    k = _h(key) % len(seq)
    return seq[k:] + seq[:k]

def zh_len(html):
    return len(re.findall(r"[\u4e00-\u9fa5]", re.sub(r"<[^>]+>", "", html or "")))

# ---------------- 产品正文池 ----------------
P_OPEN = [
 "MAO-{v}/{p} 是面向微弧氧化（MAO/等离子体电解氧化 PEO）工艺的双极性脉冲电源，额定输出 {v} V / {p} kW，额定电流约 {i} A，最大电流 {imax} A。整机按单槽长时间满载运行设计，电压 0～{v} V 连续可调，输出频率 50～2000 Hz，占空比 5%～95%，正负电荷比 1:0.1～1:1 可设定，适配铝合金、镁合金、钛合金及铝基复合材料的陶瓷化处理。",
 "本机型 MAO-{v}/{p} 定位为量产线主力规格：{v} V 电压档位覆盖铝合金与镁合金的起弧与生长区间，{p} kW 功率对应约 {i} A 额定电流，可带 40～{area} dm² 的工件面积（按 1.5 A/dm² 估算）。控制单元内置工艺配方管理，可按材质、膜厚与挂具调用参数，减少换型调机时间。",
 "MAO-{v}/{p} 双极性微弧氧化电源以“恒流为主、双极性修复”为核心控制逻辑，额定 {p} kW、{v} V，输出电流 {i} A（峰值 {imax} A）。整机支持电压线性爬升、起弧限流、生长段恒流与收尾恒压四段工艺曲线，配合快速灭弧与过流限幅，可在薄壁件与异形件上把烧蚀风险压到较低水平。",
]
P_PRINCIPLE = [
 "主回路采用交—直—交双极性拓扑：三相输入经整流与滤波形成直流母线，由两组功率单元分别承担正向与负向脉冲输出，换向桥臂以微秒级死区切换。数字控制器实时采样输出电压与电流，按设定曲线闭环调节，正向脉冲负责膜层生长，负向脉冲负责打断放电孔道、抑制弧光集中。",
 "功率级由整流单元、母线电容组、正负功率模块与输出滤波组成，控制级以 DSP 为核心，采样周期 10 μs 级，电流环带宽足以跟随 2000 Hz 脉冲设定。保护逻辑覆盖过压、过流、过温、缺相、短路与冷却异常，动作后记录故障波形，便于事后分析。",
]
P_FEATURE = [
 "功能配置上，整机提供恒流、恒压、恒功率三种模式与四段工艺曲线，面板可设电压上升速率（10～100 V/min）、正负脉冲宽度、频率与占空比；支持配方存储与 U 盘导入导出，换型时调用配方并做试片确认即可。柜内功率单元模块化，单模块故障可现场更换，减少整机停机。",
 "控制界面以触摸屏为主，实时显示电压、电流、功率、能量积算与槽液温度，历史曲线可按批次导出。工艺参数分级权限管理，操作工只能调用已审核配方，工程师可调整曲线与限值，避免误改造成批量报废。",
]
P_APPLY = [
 "适用材质与目标膜厚：铝合金（6061/6063/7075/A356）10～100 μm，镁合金（AZ91D/AM60B）15～50 μm，钛合金（TC4/纯钛）5～30 μm，铝基复合材料 20～60 μm。按电流密度 1～3 A/dm² 折算，本机型单槽可带面积约 40～{area} dm²；工件面积更大时建议并联同规格机型或选更大功率档。",
 "典型应用覆盖铝合金散热器与型材、轮毂与卡钳、镁合金汽车与 3C 结构件、钛合金植入体与航空件、铝基复合材料封装基板、纺机铝盘、建筑与光伏型材、阀门泵体耐磨件。不同材质的起弧电压与工艺窗口差异较大，换材质后需重新确认电压档位与正负比。",
]
P_INSTALL = [
 "安装与接线：电源宜布置在通风良好、远离槽体酸雾的位置，柜体四周留出 600 mm 检修空间；输入按额定功率 1.2 倍配置独立回路，输出母排截面积按额定电流选型，1000 A 以上建议铜排直连并缩短至 5 m 以内以降低压降。保护接地单独可靠连接，信号地与功率地分开。",
 "调试步骤：①空载核对面板设定与输出；②接入试片，按 30 V/min 爬升至起弧电压，观察起弧点是否密集均匀；③起弧后切恒流，把电流密度稳在 1.5～2 A/dm²；④按目标膜厚设定时间与能量积算上限；⑤收尾段降压 20%～30%，减少表面疏松层；⑥记录本批配方并保存曲线。",
]
P_PITFALL = [
 "常见误区：只看功率不看电压档位，导致高电压工艺（钛合金、厚膜）达不到起弧阈值；按平均功率估算容量，忽略起弧冲击电流，投运后频繁过流保护；把负向比例设为零追求生长速度，膜层孔隙率上升、盐雾不达标；输出电缆过长造成压降，同槽膜厚差被放大。",
 "另一个高频问题是忽略散热与槽液温度：微弧氧化全程满载，柜内温度与槽液温度互相影响，夏季高温时段若滤网堵塞，电源会进入降载保护，表现为“电流上不去”。定期清理滤网、检查水冷流量，比事后调参数更有效。",
]
P_SERVICE = [
 "交付与服务：出厂前完成满载老化、电压电流校准与绝缘耐压测试，随机提供参数档案与接线图。质保期 12 个月，提供远程诊断、故障波形分析与现场调试配合；易损件（风扇、电解电容、接触器）建议现场常备一套，模块化设计支持现场更换功率单元。",
 "选型支持：提供工件材质与牌号、单件面积、单槽装载量、目标膜厚与节拍要求，我们按电流密度反推容量并给出电压档位、正负比与冷却方式建议；特殊工况（超厚膜、超大工件、出口电网）可做非标定制与 CE/UL 适配。",
]
P_CLOSE = [
 "综上，MAO-{v}/{p} 以 {v} V / {p} kW 的规格覆盖该电压档位下的主流产能需求，双极性输出与四段工艺曲线让膜层致密度与效率可以兼顾。若需要确认具体容量、正负比或冷却方案，提供工件与工艺信息即可获得选型建议。",
 "MAO-{v}/{p} 适合把 {v} V 电压档位与 {p} kW 产能绑定的量产场景，参数可存为配方重复调用，减少对操作经验的依赖。进一步确认机型配置、交期与报价，可通过站内联系方式与我们联系。",
]

def product_body(p, key):
    i, imax = p["cur"], p["cur_max"]
    area = round(p["power"] * 1000 / 1.5 / 1000 * 0.75)  # dm² 粗略换算
    area = max(20, min(area, 400))
    fields = dict(v=p["volt"], p=p["power"], i=i, imax=imax, area=area)
    seqs = [_rot(P_OPEN, key), _rot(P_PRINCIPLE, key), _rot(P_FEATURE, key),
            _rot(P_APPLY, key), _rot(P_INSTALL, key), _rot(P_PITFALL, key),
            _rot(P_SERVICE, key), _rot(P_CLOSE, key)]
    paras = [s[0].format(**fields) for s in seqs]
    return paras

# ---------------- 技术文章补充段 ----------------
T_STEPS = [
 "调试按四步走：定材质配方 → 试片找起弧电压 → 定电流密度与时间 → 收尾与检测。每一步只改一个变量，试片结果记入工艺档案，避免多变量同时调整导致无法归因。",
 "现场落地建议三段式：先用小试片在 30 V/min 的爬升速率下找到起弧点，再按目标膜厚折算时间与能量，最后用同槽首末件做厚度对比，确认均匀性后再批量投产。",
]
T_TABLE = [
 "把参数写成表比记在经验里可靠。下表是同类工艺的常用区间，可作为试片起点，实际值需按材质、槽液与工件结构调整：电压按材质起弧阈值上浮 100～150 V，电流密度 1.5～2.5 A/dm²，频率 300～800 Hz，占空比 15%～25%，正负比 1:0.3～1:0.6。",
 "工艺窗口的本质是能量窗口。同样 2 A/dm²，用 200 Hz/25% 与 800 Hz/10% 输出的单脉冲能量相差数倍，膜层形貌完全不同，所以参数表必须与频率、占空比一起记录，单独记电流没有意义。",
]
T_WHY = [
 "为什么这件事重要：微弧氧化的膜层是在放电通道内瞬时熔融后凝固形成的，通道尺寸由单脉冲能量决定。能量过大形成熔坑与裂纹，能量不足则膜层疏松，二者都会在盐雾或疲劳测试中暴露。",
 "从成本角度看，这一环节直接决定良率与返工率。多数产线的报废并非设备能力不足，而是参数窗口没有锁定，换批、换槽、换人后参数漂移，问题在几百件之后才集中出现。",
]
T_END = [
 "把上述要点落到产线，关键是把“可复现”放在“最优”之前：先让同一配方在同一槽液、同一挂具下稳定复制，再逐步优化指标。微弧氧化的工艺改进几乎都是在这一步之后发生的。",
 "实际生产中不必追求单点最优参数。稳定、可追溯、换型快，往往比把膜层硬度再提高 100 HV 更有价值，尤其是在多品种小批量的产线上。",
]

def tech_paras(item):
    paras = [item["lead"]] + list(item["body"])
    paras.append(_rot(T_STEPS, item["slug"])[0])
    paras.append(_rot(T_TABLE, item["slug"])[0])
    paras.append(_rot(T_WHY, item["slug"])[0])
    paras.append(_rot(T_END, item["slug"])[0])
    return paras

def news_paras(item):
    paras = [item["lead"]] + list(item["body"])
    paras.append(_rot(T_WHY, item["slug"] + "n")[0])
    paras.append("对使用方而言，这类变化的直接影响在选型与验收：膜层指标要以同一测法与同一取样位置比较，设备参数要能导出并随批次归档，否则跨批次对比没有意义。")
    paras.append("落到设备层面，判断一条产线能否承接这类需求，看三件事：电压档位是否覆盖材质起弧区间、恒流精度能否支撑膜厚复现、冷却与散热能否支撑长时间满载。三项任一不足，扩产时都会以良率或节拍的形式暴露出来。")
    paras.append("对采购来说，报价单上的功率与价格不是唯一变量。把单位电耗、膜厚一致性、换型时间放进同一张对比表，才能看出不同方案在三年周期内的真实成本差异。")
    return paras

# ---------------- 英文 ----------------
EN_P_OPEN = [
 "MAO-{v}/{p} is a bipolar pulse power supply for micro-arc oxidation (MAO / plasma electrolytic oxidation, PEO). Rated output {v} V at {p} kW gives about {i} A continuous current ({imax} A peak). Voltage is adjustable from 0 to {v} V, pulse frequency 50-2000 Hz, duty cycle 5-95%, positive-to-negative charge ratio 1:0.1 to 1:1.",
 "The MAO-{v}/{p} is sized for production lines that run aluminium, magnesium and titanium parts in the same voltage band. At {v} V and {p} kW it delivers roughly {i} A, enough for 40-{area} dm2 of work area at 1.5 A/dm2, with recipe storage for fast changeover between materials and coating thickness targets.",
]
EN_P_BODY = [
 "The main circuit is an AC-DC-AC bipolar topology: a rectified DC bus feeds two power stages that generate the positive and negative pulses, switched by a bridge with microsecond dead time. A DSP controller samples output voltage and current every 10 us, closing the loop on the programmed profile. The positive pulse grows the ceramic layer, the negative pulse interrupts discharge channels and spreads the sparks.",
 "Four-stage profiles are standard: linear voltage ramp, arc-start current limit, constant-current growth and a reduced-voltage finish. Operators load an approved recipe, run a coupon, then release the batch; engineers keep the rights to edit limits, which prevents accidental parameter drift on the shop floor.",
 "Typical coating targets: aluminium 10-100 um, magnesium 15-50 um, titanium 5-30 um, aluminium matrix composites 20-60 um. Current density is normally held between 1 and 3 A/dm2. Because arc-start current can reach two to three times the rated value, current limiting and fast arc quenching matter more than nameplate power.",
 "Installation notes: keep the cabinet at least 600 mm from walls, away from acid mist, feed it from a dedicated circuit rated at 1.2 times the output power, and keep DC output cables under 5 m to limit volt drop. Commissioning runs from a coupon: ramp at 30 V/min until sparks appear, switch to constant current at 1.5-2 A/dm2, set the energy limit for the target thickness, then finish 20-30% below working voltage.",
 "Common mistakes we see: choosing kilowatts without checking the voltage ceiling (titanium and thick coatings need 600-750 V), sizing on average power and ignoring inrush, setting the negative ratio to zero for speed and paying for it in porosity, and letting long output cables spoil thickness uniformity across the tank.",
 "Every unit is aged at full load, calibrated and hipot tested before shipment, and comes with a parameter record and wiring diagram. Warranty is 12 months with remote diagnostics and commissioning support; power modules are plug-in so a failed stage can be swapped on site.",
]
EN_P_CLOSE = [
 "In short, MAO-{v}/{p} pairs a {v} V voltage ceiling with {p} kW of throughput, and the bipolar output lets density and speed be balanced rather than traded. Send part material, area and target thickness and we will confirm capacity, ratio and cooling.",
]

def product_body_en(p, key):
    i, imax = p["cur"], p["cur_max"]
    area = max(20, min(round(p["power"] * 1000 / 1.5 / 1000 * 0.75), 400))
    fields = dict(v=p["volt"], p=p["power"], i=i, imax=imax, area=area)
    out = [_rot(EN_P_OPEN, key)[0].format(**fields)]
    out += list(EN_P_BODY)
    out.append(_rot(EN_P_CLOSE, key)[0].format(**fields))
    return out

EN_TECH = {
 "lead": None,
}

def tech_paras_en(item, en_lead, en_points):
    out = [en_lead] + list(en_points)
    out.append("On the line, lock the recipe before optimising it: one material, one bath, one fixture, repeatable results, then push the numbers. Most coating problems are drift problems, not capability problems.")
    out.append("Keep voltage, current density, frequency, duty cycle and positive-to-negative ratio in the same record. A current value on its own tells you very little about the energy actually delivered to the discharge channel.")
    out.append("For purchasing decisions, compare power supplies on efficiency, current regulation accuracy and pulse metering rather than price per kilowatt; those three determine yield and energy cost over the life of the line.")
    return out
