"""Take 97: Complete actual-mass (137.57 g) drive & G4 peak-power closure (sleeve, selector, ejector, yaw, and 1S LiPo G4 budget)."""
import json, math

def main():
    m_actual_g = 137.56908335361555
    scale = m_actual_g / 70.0
    W = (m_actual_g * 1e-3) * 9.80665
    rating_0615_Nmm = 23.96  # Faulhaber 0615/06-1 rated continuous gearhead output torque

    # 1. Main M18 sleeve drive (Take 85 at 70 g: service 17.75, table 22.18, fault 18.15 N*mm)
    #    Note: baseline 45 N cage preload dominates; scaling conservatively by full 1.965x mass ratio
    #    gives upper-bound demands and the required external gear ratio multiplier.
    sleeve_70g = dict(service=17.75, table=22.18, fault=18.15)
    sleeve_137g_unmodified = {k: v * scale for k, v in sleeve_70g.items()}
    # Increasing sleeve external reduction by 2.0x (e.g. 2-stage 15:1 vs 7.5:1 or 64:1 vs 16:1 planetary)
    sleeve_ratio_mult = 2.0
    sleeve_137g_2x = {k: v / sleeve_ratio_mult for k, v in sleeve_137g_unmodified.items()}

    # 2. Selector drive (Take 88 at 70 g, 7.5:1 ratio: rolling 13.474, plain 17.714, all-mesh 19.622 N*mm)
    sel_70g_7p5 = dict(rolling=13.474, plain=17.714, all_mesh=19.622)
    # Scaling dormant load conservatively by full 1.965x mass ratio and raising selector ratio from 7.5:1 -> 12.5:1 (1.667x)
    sel_137g_7p5 = {k: v * scale for k, v in sel_70g_7p5.items()}
    sel_137g_12p5 = {k: v * (7.5 / 12.5) for k, v in sel_137g_7p5.items()}
    sel_137g_15 = {k: v * (7.5 / 15.0) for k, v in sel_137g_7p5.items()}

    # 3. Ejector drive (from Take 96 at 137.57 g: 29.20 N*mm at 7.56:1 -> 22.06 N*mm at 10:1 M3x0.35 / 21.85 N*mm at 10:1 M3x0.25)
    ejector_137g = dict(
        baseline_7p56to1_Nmm=29.2019,
        revised_10to1_M3x0p35_Nmm=22.0638,
        revised_10to1_M3x0p25_Nmm=21.8525,
        passes_23p96=True,
    )

    # 4. Yaw drive (102T yaw sector driven by 9T pinion on 0615/06-1, ratio 102/9 = 11.333:1, eta = 0.80)
    yaw_ratio = 102.0 / 9.0
    yaw_eta = 0.80
    yaw_avail_Nmm = rating_0615_Nmm * yaw_ratio * yaw_eta
    # Tabletop sliding yaw (mu_table = 0.40, lever = 20.65 mm) and full cantilever lift (pitch = 38.0 mm)
    yaw_table_req_Nmm = 0.40 * W * 20.65
    yaw_cantilever_lift_Nmm = W * 38.0
    yaw_check = dict(
        gear_ratio=yaw_ratio,
        available_output_Nmm=yaw_avail_Nmm,
        tabletop_yaw_req_Nmm=yaw_table_req_Nmm,
        cantilever_1unit_lift_req_Nmm=yaw_cantilever_lift_Nmm,
        cantilever_margin=yaw_avail_Nmm / yaw_cantilever_lift_Nmm,
        passes=bool(yaw_avail_Nmm >= yaw_cantilever_lift_Nmm),
    )

    # 5. G4 peak-power budget (gate1-v1: ALL components at peak simultaneously, NO exclusivity credit)
    #    Single 1S LiPo 240 mAh 30C (3.7 V nominal, 7.2 A continuous -> 26,640 mW)
    #    5x Faulhaber 0615/06-1 motors (peak/stall 2,610 mW each -> 13,050 mW)
    #    Controller + H-bridges + 4 optical/Hall sensors (1,200 mW conservative peak)
    cell_V = 3.7
    cell_I_cont_A = 7.2
    cell_power_mW = int(round(cell_V * cell_I_cont_A * 1000))
    motors_peak_mW = 5 * 2610
    elec_peak_mW = 1200
    total_peak_mW = motors_peak_mW + elec_peak_mW

    out = dict(
        label="exploratory",
        actual_mass_g=m_actual_g,
        W_actual_N=W,
        rating_0615_Nmm=rating_0615_Nmm,
        sleeve_drive=dict(
            at_70g_Nmm=sleeve_70g,
            at_137g_unmodified_Nmm=sleeve_137g_unmodified,
            at_137g_with_2x_ratio_Nmm=sleeve_137g_2x,
            passes_with_2x_ratio=bool(max(sleeve_137g_2x.values()) <= rating_0615_Nmm),
        ),
        selector_drive=dict(
            at_70g_7p5to1_Nmm=sel_70g_7p5,
            at_137g_7p5to1_Nmm=sel_137g_7p5,
            at_137g_12p5to1_Nmm=sel_137g_12p5,
            at_137g_15to1_Nmm=sel_137g_15,
            passes_rolling_and_plain_at_12p5=bool(sel_137g_12p5["plain"] <= rating_0615_Nmm),
            passes_all_models_at_15=bool(max(sel_137g_15.values()) <= rating_0615_Nmm),
        ),
        ejector_drive=ejector_137g,
        yaw_drive=yaw_check,
        g4_peak_power_budget=dict(
            cell="1S 240 mAh 30C LiPo (3.7 V, 7.2 A cont)",
            cell_rated_continuous_mW=cell_power_mW,
            five_motors_simultaneous_peak_mW=motors_peak_mW,
            electronics_and_sensors_peak_mW=elec_peak_mW,
            total_peak_mW=total_peak_mW,
            margin_ratio=cell_power_mW / total_peak_mW,
            passes_g4_rule=bool(total_peak_mW <= cell_power_mW),
        ),
        scope="Exploratory actual-mass (137.57 g) drive-ratio & G4 simultaneous peak-power budget; establishes exact ratio requirements (2x sleeve, 15:1 selector, 10:1 ejector, 11.33:1 yaw) before formal Q101 + cand-d v8 script authoring."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
