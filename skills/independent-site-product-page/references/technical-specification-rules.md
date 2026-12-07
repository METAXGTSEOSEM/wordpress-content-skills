# Technical specification and unit rules

Use a consistent Parameter | Specification table in publication language. Preserve source terminology when its meaning differs; do not merge distinct concepts merely to standardize a label. Record claim ID, source locator, original value/unit, quantity, scope, rating basis, conditions, status and proposed display value in the evidence ledger. User-reported capacity is not automatically certified SWL or rated capacity.

| Parameter group | Preferred English labels (where applicable) |
|---|---|
| Upender / tilter | Load Capacity, Rated Load Capacity (only confirmed), Rotation Angle, Turning Time, Platform Dimensions, Drive Type, Workpiece Dimensions, Installation Type |
| Lift table | Rated Load Capacity, Platform Dimensions, Lifting Height, Closed Height, Raised Height, Lifting Speed, Drive Type, Duty Cycle |
| Cargo / freight lift | Rated Load Capacity, Platform Dimensions, Travel Height, Number of Stops, Loading Direction, Drive Type, Installation Requirements |
| General | Overall Dimensions, Equipment Weight, Motor Power, Supply Voltage, Control System, Operating Temperature, Cycle Time |

Do not treat these as mandatory fields or derive a rating from a class name. Maximum load, rated load, static/dynamic load, test load, net payload and gross machine weight are distinct. Travel height differs from raised height; platform size differs from overall dimensions. Identify dimension order and coordinate orientation if known. Do not assume personnel lifting suitability from goods-lift imagery. Only include standards, certificates, safety features and performance guarantees if scope and evidence support the exact claim; request engineering confirmation for critical unknowns.

Statuses: ACTUAL (observed/documented configuration), RATED (confirmed rated value and basis), CONFIGURABLE (documented supported range), OPTIONAL (confirmed option, not installed), UNKNOWN, CONFLICT. Never make an option an installed feature or derive a series range from a handful of machines. Unknown/conflicting values are omitted from publishable tables, recorded privately; if essential to page identity or safety, block approval of affected claims.

## Unit conversion

Retain the original engineering unit as primary unless the user explicitly requests another display system. Never silently convert a source value. Only convert an identified quantity with explicit source units and suitable deterministic calculator; keep original and converted values, method and rounding. Mass and force are different quantities; do not convert a mass rating to a force without a specified engineering model and verified conditions. Do not treat lb as lbf, kg as kgf, motor power as hydraulic power, or temperature differences as absolute temperatures. Preserve ranges, tolerances, bounds and test conditions. Do not add false precision; use approximate labeling for rounded conversions.

- Metric tonne = 1000 kg; US short ton = 2000 lb; imperial long ton = 2240 lb; 1 lb = 0.45359237 kg exactly.
- 1 in = 25.4 mm; 1 ft = 304.8 mm exactly. Do not assume unspecified dimension units.
- A bare `ton`, `tons`, `T` or ambiguous `160-ton` source is not enough to infer metric, short or long tons. Ask when the unit is material; otherwise preserve the user-stated value as unresolved in private notes and omit a definitive unit-specific public capacity claim.
- Example: verified 160 metric tonnes = 160000 kg, approximately 352740 lb or 176.37 US short tons. This is a synthetic conversion, not product evidence.

Optional local standard-library helper: [product checks](../scripts/product_checks.py). Supported quantities are mass and length only. For other conversions use an appropriate verified tool or retain original units. Review source and display values before and after language editing; no new unit conversion during Humanizer.
