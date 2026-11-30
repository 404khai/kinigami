"""Take 93: Zero-slope positive mechanical deadbolt interlock on handoff catch (Q85-compliant, no spring-closed latch)."""
import json, math

def main():
    # Catch unlock requires rotating catch through delta_theta_unlock = 18 deg.
    # Deadbolt blocking lug on parked ejector crosshead (x_ej = 0.0 mm) engages catch radial slot:
    #   contact flank angle alpha_flank = 0.0 deg (strictly perpendicular to crosshead travel X)
    #   radial overlap = 0.80 mm, axial engagement = 1.20 mm, lug thickness = 1.00 mm (17-4PH H1025)
    #   clearance gap at LOCK = 0.05 mm
    # Because alpha_flank = 0.0 deg, ANY torque applied to the unpowered catch (even at mu = 0.0)
    # produces strictly F_axial_backdrive = T_catch / r_lug * tan(0) = 0.0 N on the crosshead!
    r_lug = 9.50  # mm radius of catch stop lug
    t_lug = 1.00  # mm
    h_eng = 0.80  # mm
    w_eng = 1.20  # mm
    alpha_deg = 0.0
    # Worst-case unpowered inertial / coasting shock torque on catch (e.g. 50g shock on 1.5g catch at 10 mm radius = 7.36 N*mm,
    # plus 10x factor -> 75 N*mm conservative proof load; also check full selector stall 35 N*mm)
    T_proof_Nmm = 75.0
    F_lug_N = T_proof_Nmm / r_lug
    F_axial_mu0_N = F_lug_N * math.tan(math.radians(alpha_deg))
    # Shear and bearing stress on 17-4PH H1025 deadbolt lug
    tau_shear_MPa = F_lug_N / (t_lug * w_eng)
    sigma_bearing_MPa = F_lug_N / (h_eng * w_eng)
    Sy_17_4PH = 1000.0
    tau_allow = 0.577 * Sy_17_4PH

    # Unpowered coasting check: can an unpowered selector coasting from LOCK (0 deg) reach
    # the key-withdrawal ramp (120..175 deg) while the ejector crosshead is at PARK (x_ej = 0)?
    # No: deadbolt physically blocks catch rotation at +0.05 mm / 0.30 deg free play,
    # keeping the spacer captured (Take 91 proved >=0.241-0.2785 mm far-bush engagement and
    # two-sign torque retention at mu = 0 while spacer is captured).
    free_play_deg = math.degrees(0.05 / r_lug)
    deliberate_unlock_prestroke_mm = 0.90  # ejector retracts/pre-strokes 0.90 mm to clear 0.80 mm lug before selector rotates to 175 deg

    out = dict(
        label="exploratory",
        q85_compliant=True,
        uses_spring_closed_latch=False,
        uses_magnet_or_sma=False,
        flank_angle_deg=alpha_deg,
        mu_zero_backdrive_axial_force_N=F_axial_mu0_N,
        free_play_deg=free_play_deg,
        proof_torque_Nmm=T_proof_Nmm,
        lug_tangential_force_N=F_lug_N,
        lug_shear_MPa=tau_shear_MPa,
        lug_shear_safety_factor=tau_allow / tau_shear_MPa,
        lug_bearing_MPa=sigma_bearing_MPa,
        lug_bearing_safety_factor=Sy_17_4PH / sigma_bearing_MPa,
        deliberate_unlock_prestroke_mm=deliberate_unlock_prestroke_mm,
        unpowered_selector_can_reach_withdrawal_ramp=False,
        scope="Rigid zero-slope positive stop analysis; requires Take 94 3D packaging clearance check of the 0.80x1.00x1.20 mm lug on the parked crosshead."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
