**`AUTO-LONG-005.json`**

| Target & Field | Replace From | Replace With | Justification |
| --- | --- | --- | --- |
| `operational_design_domain.environmental_conditions` | `"Daylight, dry weather"` | `"Daylight (ambient illumination >= 2000 lux), dry weather"` | Aligns with FMVSS 127 daylight track test illumination criteria (`>= 2000 lux`) and maintains parity with earlier scenarios. |
| `REQ-SYS2-DBS-001` (`preconditions`) | `"VehSpd_kph >= 70.0 and DriverBrakePedal_pct >= 10.0"` | `"VehSpd_kph >= 70.0 and VehSpd_kph <= 100.0 and DriverBrakePedal_pct > 10.0"` | Enforces the upper ODD speed limit (`100.0 km/h`, matching FMVSS 127 Sec III.H.5) and fixes the `>= 10.0` vs. `> 10.0%` inequality mismatch with `statement`. |
| `REQ-SYS2-DBS-001` (`postconditions`) | `"TotalEffectiveDecel_mps2 >= 6.86"` | `"AEB_DecelBoostRequest_mps2 > 0.0 and TotalEffectiveDecel_mps2 >= 6.86"` | Binds the declared output signal `AEB_DecelBoostRequest_mps2` (referenced in `statement` but omitted from `postconditions`) so the assertion verifies active DBS supplementation. |
| `TC-SYS5-DBS-001` (`expected_assertions`) | `"TotalEffectiveDecel_mps2 >= 6.86"` | `"AEB_DecelBoostRequest_mps2 >= 2.94 and TotalEffectiveDecel_mps2 >= 6.86"` | Verifies the required supplemental boost ($6.86 - 3.92 = 2.94\text{ m/s}^2$) alongside total deceleration when `ManualBrakeDecel_mps2` is `3.92 m/s^2` ($0.4g$).|