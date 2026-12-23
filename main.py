import os
from pathlib import Path

entry = """Suede & Grain | Inspired by Santal 33
10.00 g concentrate. All amounts in grams. EO = essential oil.
Top: bergamot FCF EO 0.50, cardamom EO 0.20.
Heart: Hedione 1.50, methyl ionone gamma 0.60.
Base: Santalum album EO 3.20, Sandalore 1.40, Iso E Super 1.40, Virginia cedarwood EO 0.80, guaiacwood EO (50%) 0.25, Suederal (10%) 0.15.
Use premixed stocks in perfumer's alcohol (% by weight). Weigh as supplied.
1. Wear gloves. In a clean 100 mL glass bottle on a 0.01 g scale, weigh base, heart, then top. Cap, swirl and rest 48 hours.
2. Add 40.00 g perfumer's alcohol (1:4 by weight, 20% concentrate, 50.00 g total). Swirl, seal and macerate 3 weeks in a cool, dark cupboard.
3. Test on paper.
Skin safety: Check IFRA Category 4 limits before skin use. Never apply concentrate. Patch-test finished perfume on a small inner-arm spot twice daily for 7 days. Wash off and stop if irritated. Keep away from flames."""
assert 1 <= len(entry) <= 1000
path = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(entry + "\n", encoding="utf-8")
path.chmod(0o644)
