"""Detailed eccentric triplex plunger pump assembly for the UG NX resume project."""
from math import cos, radians, sin
from engineering_primitives import *


def flange_bolts_x(parts,x,y,z,r,count,prefix):
    for i in range(count):
        a=radians(i*360/count)
        yy=y+r*cos(a); zz=z+r*sin(a)
        parts.append(cx(4,22,(x,yy,zz),f"{prefix}_{i+1:02d}",DARK))


def valve_module(parts,x,y,z,prefix):
    parts.extend([
        cz(26,70,(x,y,z),prefix+"_valve_body",ORANGE),
        cz(20,10,(x,y,z+40),prefix+"_seat",STEEL),
        cz(13,8,(x,y,z+48),prefix+"_poppet",DARK),
        cz(8,45,(x,y,z+70),prefix+"_spring",STEEL),
        cz(28,16,(x,y,z+102),prefix+"_plug",DARK),
    ])
    bolt_circle_z(parts,(x,y),21,6,z+107,prefix+"_plug_bolt",4)


def plunger_module(parts,y,index):
    prefix=f"cylinder_{index}"
    parts.extend([
        cx(48,145,(255,y,160),prefix+"_liner_housing",ORANGE),
        cx(37,155,(255,y,160),prefix+"_replaceable_liner",STEEL),
        cx(24,215,(125,y,160),prefix+"_plunger_40cr",LIGHT),
        cx(31,36,(223,y,160),prefix+"_packing_set",DARK),
        cx(43,24,(202,y,160),prefix+"_gland_nut",ORANGE),
        bx(86,105,105,(340,y,160),prefix+"_head_block",ORANGE),
        cx(20,55,(389,y,160),prefix+"_outlet_passage_envelope",BLUE),
        bx(55,72,72,(30,y,160),prefix+"_crosshead",STEEL),
        cx(22,76,(-20,y,160),prefix+"_connecting_pin",DARK),
        beam_xz((-75,y,160),(-5,y,160),34,34,prefix+"_connecting_rod",STEEL),
    ])
    flange_bolts_x(parts,335,y,160,39,8,prefix+"_head_bolt")
    valve_module(parts,350,y-30,265,prefix+"_suction")
    valve_module(parts,350,y+30,265,prefix+"_discharge")


def gen_step():
    p=[]
    # skid and drive motor
    p.extend([
        bx(980,520,30,(0,0,15),"pump_skid_base",DARK),
        bx(900,40,70,(0,-210,65),"skid_front_channel",MID),bx(900,40,70,(0,210,65),"skid_rear_channel",MID),
        bx(50,420,70,(-360,0,65),"skid_left_crossmember",MID),bx(50,420,70,(360,0,65),"skid_right_crossmember",MID),
        bx(310,270,28,(-330,0,115),"motor_slide_plate",STEEL),
        cx(95,260,(-330,0,205),"drive_motor_stator",DARK),
        cx(112,26,(-465,0,205),"motor_fan_cover",MID),
        bx(120,85,65,(-330,0,315),"motor_terminal_box",DARK),
        cx(28,115,(-155,0,205),"motor_output_shaft",STEEL),
        cx(78,120,(-115,0,205),"flexible_coupling",ORANGE),
        bx(230,220,210,(-110,0,205),"coupling_guard",YELLOW),
    ])
    # crankcase shell made from detailed plates/ribs, one side open for cutaway visibility
    p.extend([
        bx(430,440,28,(65,0,105),"crankcase_bottom",ORANGE),
        bx(430,28,330,(65,206,260),"crankcase_rear_wall",ORANGE),
        bx(28,440,330,(-136,0,260),"crankcase_drive_wall",ORANGE),
        bx(28,440,330,(266,0,260),"crankcase_front_wall",ORANGE),
        bx(430,28,65,(65,-206,125),"cutaway_lower_lip",ORANGE),
        bx(430,28,55,(65,-206,395),"cutaway_upper_lip",ORANGE),
        bx(430,440,22,(65,0,430),"crankcase_top_cover",DARK),
        bx(160,130,16,(70,0,450),"inspection_cover",MID),
    ])
    for i,x in enumerate((-110,-20,70,160,240),1):
        p.extend([bx(14,28,280,(x,220,260),f"rear_case_rib_{i}",ORANGE),bx(14,28,80,(x,-220,145),f"front_lower_rib_{i}",ORANGE)])
    # eccentric shaft, counterweights, bearings and oil seals
    p.extend([
        cx(38,520,(40,0,225),"eccentric_drive_shaft",STEEL),
        cx(62,46,(-105,0,225),"drive_side_roller_bearing",DARK),
        cx(62,46,(190,0,225),"non_drive_roller_bearing",DARK),
        cx(50,18,(-138,0,225),"drive_side_oil_seal",BLUE),
        cx(50,18,(218,0,225),"non_drive_oil_seal",BLUE),
    ])
    for i,(x,ang) in enumerate(((-45,0),(45,120),(135,240)),1):
        p.extend([
            cx(68,38,(x,0,225),f"eccentric_cam_{i}",ORANGE),
            cx(32,46,(x,28*cos(radians(ang)),225+28*sin(radians(ang))),f"eccentric_journal_{i}",STEEL),
            bx(30,115,90,(x,0,225),f"counterweight_{i}",DARK),
        ])
    # three plunger cylinders
    for i,y in enumerate((-125,0,125),1): plunger_module(p,y,i)
    # suction/discharge manifolds, pulsation dampener and gauges
    p.extend([
        cy(52,440,(390,0,105),"suction_manifold",BLUE),
        cy(42,440,(410,0,380),"discharge_manifold",RED),
        cx(46,120,(470,0,105),"suction_inlet_flange",BLUE),
        cx(38,120,(480,0,380),"discharge_outlet_flange",RED),
        cz(82,230,(270,185,515),"pulsation_dampener_body",ORANGE),
        cz(38,70,(270,185,665),"pulsation_dampener_neck",DARK),
        cz(46,18,(270,185,715),"gas_charge_cap",DARK),
        cz(26,18,(390,145,475),"pressure_gauge_body",LIGHT),
        bx(12,50,50,(390,145,500),"pressure_gauge_face",LIGHT),
        cz(12,90,(390,145,425),"gauge_isolation_valve",DARK),
    ])
    flange_bolts_x(p,525,0,105,38,8,"suction_flange_bolt")
    flange_bolts_x(p,535,0,380,32,8,"discharge_flange_bolt")
    # lubrication system and guards
    p.extend([
        bx(180,110,110,(-40,160,370),"lubrication_pump_module",BLUE),
        bx(130,70,65,(-40,160,455),"oil_filter",LIGHT),
        cy(8,300,(60,0,420),"oil_distribution_header",STEEL),
        bx(160,80,95,(130,-155,470),"oil_level_monitor",LIGHT),
        bx(280,220,300,(-320,0,245),"motor_safety_guard",YELLOW),
        bx(150,75,65,(300,-205,440),"nameplate_panel",DARK),
    ])
    for i in range(9): p.append(cz(4,70,(-40+i*22,0,400),f"oil_line_{i+1}",BLUE))
    # foundation fasteners and cover bolts
    for i,(x,y) in enumerate(((-430,-220),(-430,220),(430,-220),(430,220)),1): p.append(bolt_z((x,y,45),32,14,f"skid_anchor_{i}"))
    for i,x in enumerate((-100,-20,60,140,220),1):
        p.extend([bolt_z((x,-180,438),16,6,f"top_cover_front_bolt_{i}"),bolt_z((x,180,438),16,6,f"top_cover_rear_bolt_{i}")])
    return assembly(p,"eccentric_triplex_plunger_pump_cutaway_assembly")

if __name__ == "__main__": pass
