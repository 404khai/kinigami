"""Take 93: Honest G6 readiness & post-pilot separation envelope summary."""
import json

def main():
    # Summarize exact verified envelope vs open post-pilot table-box deficit
    out = dict(
        label="exploratory",
        closed_in_takes_83_to_93=dict(
            envelope_mm=59.989588,
            registered_inter_kin_pairs_clear=142129,
            steel_cage_peak_MPa=195.01,
            steel_cage_yield_margin=5.13,
            aligned_R3_toe_GPa=0.872,
            skewed_trunnion_bounds_clear="50/50",
            relay_bearing_static_margin=2.39,
            dry_selector_Nmm=[17.71, 17.49],
            dry_ejector_35N_Nmm=15.29,
            dry_ejector_53p5N_Nmm=23.21,
            assembled_M18_nut_extraction=True,
            lids_12mm_withdrawal=True,
            positive_mu0_two_sign_hold_with_captured_spacer=True,
            zero_slope_deadbolt_blocks_unpowered_catch_rotation=True,
        ),
        remaining_g6_items=[
            "Package Take 93 widened Station 1 mortise + 17-4PH H1025 front insert ring (mass delta +2.95 g) and 0.80x1.00x1.20 mm crosshead deadbolt lug in Take 94 without breaking <=60.0 mm or 70k/142k clearances.",
            "Resolve post-pilot 26.9 N lateral-support deficit in the full adverse table-load wrench box (or document explicit G6 operating envelope where neighbor separation is driven under bounded lateral load).",
            "Formal promotion sequence (not yet started): revision decision -> archive v7 declaration -> regenerate cand-d v8 -> independent retention & originality reviews -> clean-tree official run 13."
        ],
        gate_run=False
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
