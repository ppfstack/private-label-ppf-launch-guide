#!/usr/bin/env python3
"""
PPFStack Landed Cost & Dual-Brand Shop Margin Calculator
Canonical web calculator: https://ppfstack.com/#calculator
"""
import argparse

MARKETS = {
    "US": {"name": "United States (Sea LCL)", "legacy_roll": 1600, "landed_pro_roll": 590, "duty_note": "HS 3919.90 + Section 301 (~25-30.8% est.)"},
    "GCC": {"name": "UAE / Saudi / GCC", "legacy_roll": 1480, "landed_pro_roll": 485, "duty_note": "5% GCC duty + 5-15% VAT"},
    "EU": {"name": "European Union / UK", "legacy_roll": 1580, "landed_pro_roll": 520, "duty_note": "~6.5% EU MFN duty + reclaimable VAT"},
    "AU": {"name": "Australia / NZ", "legacy_roll": 1520, "landed_pro_roll": 495, "duty_note": "0-5% ChAFTA duty + 10% GST"},
    "SEA": {"name": "Southeast Asia", "legacy_roll": 1300, "landed_pro_roll": 470, "duty_note": "ASEAN-China FTA preferential rate"},
}


def calculate(market_code: str, monthly_rolls: int, house_share: float) -> None:
    m = MARKETS[market_code.upper()]
    house_rolls = monthly_rolls * house_share
    legacy_rolls = monthly_rolls - house_rolls

    old_monthly = monthly_rolls * m["legacy_roll"]
    new_monthly = legacy_rolls * m["legacy_roll"] + house_rolls * m["landed_pro_roll"]
    monthly_savings = old_monthly - new_monthly
    annual_savings = monthly_savings * 12
    pallet_payback_months = 24800 / monthly_savings if monthly_savings > 0 else float("inf")

    print(f"=== PPFStack Dual-Brand Economics ({m['name']}) ===")
    print(f"Customs Reference       : {m['duty_note']}")
    print(f"Monthly Volume          : {monthly_rolls} rolls/mo ({int(house_share*100)}% own brand / {int((1-house_share)*100)}% flagship)")
    print(f"100% Legacy Film Spend  : ${old_monthly:,.0f} / month")
    print(f"Dual-Brand Film Spend   : ${new_monthly:,.0f} / month")
    print(f"Extra Gross Profit Lift : +${monthly_savings:,.0f} / month (+${annual_savings:,.0f} / year)")
    print(f"$24,800 (60-Roll Pallet): ~{pallet_payback_months:.1f} months payback")
    print("Interactive calculator  : https://ppfstack.com/#calculator")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Private-Label PPF Landed Cost & Shop Margin Calculator")
    p.add_argument("--market", choices=list(MARKETS.keys()), default="US")
    p.add_argument("--monthly-rolls", type=int, default=15)
    p.add_argument("--house-share", type=float, default=0.60, help="Fraction of installs shifted to own brand (0.0-1.0)")
    args = p.parse_args()
    calculate(args.market, args.monthly_rolls, args.house_share)
